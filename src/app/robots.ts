/**
 * This route serves `robots.txt`. The file lets every crawler crawl every path. It also gives the
 * sitemap's address at the canonical origin.
 */

import type { MetadataRoute } from "next";

import { siteUrl } from "@/lib/site";

/** Returns the route's content. */
export default function robots(): MetadataRoute.Robots {
  return {
    rules: { userAgent: "*", allow: "/" },
    sitemap: `${siteUrl()}/sitemap.xml`,
  };
}
