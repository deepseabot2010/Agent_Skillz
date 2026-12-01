# Type selection

| Page | Primary type | Often also | Notes |
| --- | --- | --- | --- |
| Home / about | `Organization` (or subtype: `LocalBusiness`, `OnlineStore`, `NGO`, `Corporation`) | `WebSite` (home only), `BreadcrumbList` not needed on home | Put organization markup on the home page or one about page, not necessarily every page |
| Location/branch page | `LocalBusiness` subtype | `BreadcrumbList` | Real address, phone and hours as shown on the page |
| Nonprofit | `NGO` (schema.org subtype of Organization) or `Organization` | `Event`, `DonateAction` only if visible | Google documents Organization properties; no special nonprofit rich result |
| Blog / news / guide | `Article` / `BlogPosting` / `NewsArticle` | `BreadcrumbList`, `Person` (author), `VideoObject` | Author and dates must be visible |
| Product page | `Product` + `Offer` | `AggregateRating`/`Review` (only real, visible), `BreadcrumbList`, `Brand` | Variants: one Product per distinct page/URL; do not use `AggregateOffer` for variants |
| Collection/category | `CollectionPage` + `ItemList` (optional) | `BreadcrumbList` | Avoid marking each list item as a full Product with ratings |
| Event page | `Event` | `Organization` (organizer), `Place`, `Offer` | One Event per distinct date/location with its own URL |
| Video page | `VideoObject` | `Article` | Needs thumbnail and upload date |
| Person/profile | `Person` or `ProfilePage` | - | Public-facing facts only |
| FAQ / how-to content | Usually none for Google results | `FAQPage`/`HowTo` only for non-Google consumers | See [feature-status.md](feature-status.md) |
| Site-wide | `WebSite` with `name`, `url` (site name) | - | `SearchAction` no longer drives a Google feature |

Rules: pick the most specific true subtype; one main entity per page; connect entities with `@id` (stable fragment URLs such as `https://example.com/#organization`); keep `@id`s identical across pages so entities resolve to one thing.
