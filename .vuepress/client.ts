import { defineClientConfig } from "vuepress/client";

// The navbar is sticky and 4rem (64px) high. Anchor jumps are performed by
// the router with an explicit scroll offset, which ignores CSS
// `scroll-margin-top`, so the offset is applied here instead: it lands the
// heading 88px below the top edge, clear of the navbar. The catalog plugin
// uses the same 88px offset (see `.vuepress/theme/lib/node/resolvePlugins.js`),
// so the highlighted item follows the heading that is actually in view.
const NAVBAR_OFFSET = 88;

export default defineClientConfig({
  enhance({ router }) {
    router.options.scrollBehavior = (to, _from, savedPosition) => {
      if (savedPosition) return savedPosition;
      if (to.hash) return { el: to.hash, top: NAVBAR_OFFSET };
      return { top: 0 };
    };
  },
});
