/** This route serves `sitemap.xml`, which lists the site's one page at the canonical origin. */

import type { MetadataRoute } from "next";

import { siteUrl } from "@/lib/site";

/** Returns the route's content. */
export default function sitemap(): MetadataRoute.Sitemap {
  return [{ url: `${siteUrl()}/`, changeFrequency: "weekly", priority: 1 }];
}
