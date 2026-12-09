Version Logic action
====================

## COPYRIGHT
Copyright (C) 1999-2025 Ibexa AS (formerly eZ Systems AS). All rights reserved.

## LICENSE
This source code is available separately under the following licenses:

A - Ibexa Business Use License Agreement (Ibexa BUL),
version 2.3 or later versions (as license terms may be updated from time to time)
Ibexa BUL is granted by having a valid Ibexa DXP (formerly eZ Platform Enterprise) subscription,
as described at: https://www.ibexa.co/product
For the full Ibexa BUL license text, please see:
- LICENSE-bul file placed in the root of this source code, or
- https://www.ibexa.co/software-information/licenses-and-agreements (latest version applies)

AND

B - Ibexa Trial and Test License Agreement (Ibexa TTL),
version 2.2 or later versions (as license terms may be updated from time to time)
Trial can be granted by Ibexa, reach out to Ibexa AS for evaluation access: https://www.ibexa.co/about-ibexa/contact-us
For the full Ibexa TTL license text, please see:
- LICENSE file placed in the root of this source code, or
- https://www.ibexa.co/software-information/licenses-and-agreements (latest version applies)


## Rules

Outputs `previousTag`, the tag a release is compared with (`prevFullTag` is the latest full release
lower than `currentTag`; an empty value or `null` means there is none):

| `currentTag`             | `previousTag`                                                       |
|--------------------------|---------------------------------------------------------------------|
| `vX.Y.Z` (patch)         | `vX.Y.(Z-1)`                                                        |
| `vX.Y.0` (minor)         | `vX.(Y-1).0`                                                        |
| `vX.0.0` (major)         | `prevFullTag` if it belongs to an earlier major, else `v(X-1).0.0`  |
| `vX.0.0-alpha1/beta1`    | `prevFullTag` (required, must belong to an earlier major)           |
| `vX.Y.0-alpha1/beta1`    | `vX'.Y'.0` from `prevFullTag`, else `vX.(Y-1).0`                    |
| `vX.Y.Z-alpha1/beta1`    | `vX.Y.(Z-1)`                                                        |
| `vX.Y.Z-rc1`             | `vX.Y.Z-beta1`                                                      |
| `vX.Y.Z-<type><N>`       | `vX.Y.Z-<type><N-1>`                                                |
