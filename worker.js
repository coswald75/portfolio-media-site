// Thin Worker in front of the static assets.
//
// Only job: redirect legacy URL prefixes to their new namespaced paths so
// links already shared keep working. Everything else is served from assets.

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // Legacy single-album pages: /songs/<slug>.html -> /sample-album/<slug>.html
    if (url.pathname.startsWith("/songs/")) {
      const rest = url.pathname.slice("/songs/".length);
      return Response.redirect(`${url.origin}/sample-album/${rest}`, 301);
    }

    return env.ASSETS.fetch(request);
  },
};
