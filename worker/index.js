// rocketsalad-website: serves the Impassable page at /impassable from R2 (bucket rocketsalad-website, binding WEBSITE_BUCKET).
const SECURITY = {
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "strict-origin-when-cross-origin",
  "X-Frame-Options": "SAMEORIGIN",
  "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
  "Strict-Transport-Security": "max-age=31536000",
};
const TYPES = { html: "text/html; charset=utf-8", txt: "text/plain; charset=utf-8", png: "image/png", svg: "image/svg+xml", xml: "application/xml; charset=utf-8" };

const GAME = "/impassable";
function redirect(url, path, status) {
  return new Response(null, { status, headers: { ...SECURITY, Location: url.origin + path + url.search, "Cache-Control": status === 301 ? "public, max-age=3600" : "no-store" } });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname.startsWith("www.")) {
      url.hostname = url.hostname.slice(4);
      return Response.redirect(url.toString(), 301);
    }
    if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method not allowed", { status: 405 });
    // The game lives at /impassable. The root is reserved for the studio's own page later, so it
    // redirects there temporarily (302, not 301: this is meant to be replaced, not kept).
    const path = url.pathname;
    if (path === "/") return redirect(url, GAME, 302);
    if (path === GAME + "/" || path === "/index.html" || path === GAME + ".html") return redirect(url, GAME, 301);
    const key = path === GAME ? "index.html" : decodeURIComponent(path.slice(1));
    const object = await env.WEBSITE_BUCKET.get(key);
    if (!object) return redirect(url, GAME, 302);
    const ext = key.split(".").pop().toLowerCase();
    const headers = new Headers(SECURITY);
    headers.set("Content-Type", TYPES[ext] || "application/octet-stream");
    headers.set("ETag", object.httpEtag);
    headers.set("Cache-Control", ext === "png" ? "public, max-age=86400" : "public, max-age=300");
    return new Response(request.method === "HEAD" ? null : object.body, { headers });
  },
};
