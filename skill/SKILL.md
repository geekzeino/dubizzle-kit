---
name: dubizzell
description: Sell used items on dubizzle.com.eg (Egypt) - write AR+EN listings, price them, clean photos (declutter/dust via ChatGPT image edit), post or edit ads in the user's real Chrome over CDP, and manage expiry/repost. Triggers: dubizzle, dubizzell, olx egypt, sell my X, post ad, edit my ad, relist/repost ad.
---

# dubizzell - dubizzle Egypt selling runbook (built 2026-12-13/14)

## Account and live ads (posted 2026-12-13, free ads, all Negotiable, pickup B1 Madinaty)
| Item | Ad ID | Price EGP | Photo folder |
|---|---|---|---|
| Logitech MX Vertical mouse | 209747045 | 3,400 | mouse |
| Wacom Intuos Pro M PTH-660 | 209747047 | 16,500 | wacom |
| Yamaha P-45 + X-stand + pedal (+ iPad adapter gift) | 209747048 | 19,500 | piano2 |
| IKEA THYGE desk | 209747049 | 4,500 | desk |
| ASUS TUF VG32VQ monitor | 209747050 | 8,500 | monitor |
| Blue Yeti (USB port flaw) + pop filter | 209747051 | 2,500 | yeti2 |
| Xiaomi Smart Air Purifier 4 Compact (filter needs replacing, old one inside) | 209747264 | 2,500 | purifier |

- Photos (final, upload order = filename order): Ryzen `~/Pictures/dubizzle-2026-12-13/<folder>/NN.jpg`. Rejected/removed shots: `.../unused/` (never deleted). Raw phone shots: `new-raw/`, `new-raw2/`.
- Titles, AR+EN descriptions, prices: `~/scripts/dubizzle/tools/items.json` (keys: piano, mouse, wacom, desk, monitor, yeti, purifier).
- Tools: `~/scripts/dubizzle/tools/` (copy to `/tmp/dbz-tools` before use: scripts import from there; run from the Dell, they call `ssh host` for Ryzen paths).

## Backup for other PCs/agents
- PUBLIC repo https://github.com/geekzeino/dubizzle-kit (no login needed; zip: https://github.com/geekzeino/dubizzle-kit/releases/download/v2026-12-14/dubizzle-kit-20261214.zip) (LISTINGS.md, photos/, raw/, tools/, skill/); full zip on release v2026-12-14. Get it: `gh repo clone geekzeino/dubizzle-kit` or `gh release download v2026-12-14 -R geekzeino/dubizzle-kit`. Local copy: Ryzen ~/dubizzle-kit and ~/scripts/dubizzle/dubizzle-kit-20261214.zip.

## Expiry and relisting (checked 2026-12-14, help.dubizzle.com.eg)
- Free ads live 30 days -> these expire 12 Jan 2027 ("Your ad expires on 12/01/2027" is DD/MM). No free extension.
- After expiry: re-post from My Ads (free or package ads can be re-posted). Expired ads can only be deleted, not edited.
- Do NOT delete + re-create the same item: counts as a duplicate and can be rejected. Free-ad cap: 5 per 30 days in Electronics/Mobiles/Furniture, 10 in most others.
- Paid "Refresh"/"Featured" = spending money: never buy without the user's explicit OK.
- Every edit sends the ad back to review ("Thanks for waiting"); new images 403 publicly until approved.

## Listing rules the user set
- Arabic first, English below (same content). Keep Negotiable ON; price at the researched sweet spot.
- Add a `💰` line: official new price + where (with a compact price screenshot as the LAST photo) and what used ones sell for.
- Be honest: list what is missing (e.g. Wacom = pen + box only, no stand/nibs), flaws shown in photos (Yeti USB port).
- No "photos were edited" note. No cable mention on the Wacom. No pickup, location, delivery or "buyer handles transport" lines at all (dubizzle shows the area; delivery is agreed in chat).
- Pricing method: 3+ web searches (Amazon.eg, Jumia, local shops, dubizzle comps); ask ~10% above the target to leave haggle room.

## Photo rules (user complaints, all binding)
- Every ad shows ITS OWN correct photos, no repeats (md5-check the folder; the 2026-12-13 bug put one label photo on 20 tiles).
- Declutter + dust removal via the ChatGPT image-edit lane: `~/.claude/skills/thumbnail-prompting/scripts/thumbgen.py --raw --no-crop --out DIR --ideas X.jsonl --ref IMG [--ref IMG2] --n 3 --jobs 3`. About half the requests fail ("Tool choice image_generation not found" / relay timeout): loop up to 3 rounds until >=1 output.
- Prompts: "Edit this photo. Keep <product> EXACTLY the same ... Change only: ...". Never change the product, labels, real scratches, lighting.
- Realism bar (user 2026-12-14): products must stand ON a surface (no floating), keep natural screen reflections/glare, no studio/CGI look, no half-cropped objects at frame edges (e.g. a piano cut at the top), no hands gripping the item inside a box, no dusty close-ups.
- Judge every edited photo blind before publishing (headless judges when available; if none, judge yourself on loop: view full-res + zoom crops of logos/text, reject, re-edit, re-judge). Only PASS shots go public.
- Monitor fix that passed: edit from the clean shot, "pull the camera back ~1.5 m so the white desk top and its front edge are clearly visible, contact shadow under the base, keep glare".

## CDP mechanics (user's Chrome on 127.0.0.1:9224, Origin header exactly http://127.0.0.1:9224)
- Background tabs only: `newtab.py URL` -> targetId (Target.createTarget background:true). Never bringToFront/activateTarget, never Storage.*, never Browser.close. Close only your own tabs with Target.closeTarget.
- Hidden tabs throttle timers: wait in Python, not page setTimeout.
- Edit flow: `nav.py <tid> https://www.dubizzle.com.eg/en/edit/<ID>?action=edit` then `reimg.py <folder> <tid> [itemKey]`: removes all images, uploads the folder via DOM.setFileInputFiles on `input[type=file][name=photos]`, checks count/no "Upload error"/no blob/unique srcs, optionally sets title/description/price from items.json (React-safe prototype setter + input/change events), clicks Continue. Success URL contains `/payments/packages/consume/limits/<ID>/success` - do NOT buy the package upsell shown there.
- New ad: `fill.py` (category path, upload, fields, Cairo location), `dd.py <tid> <fieldId> <value>` for dropdowns, `city.py` (Madinaty), `post.py` (Post now). Desk category needs the 3rd level "Office Desks".
- Text-only edit: `txtsave.py <itemKey> <tid> <ID>` (sets description from items.json, saves, no photo re-upload).
- Verify uploads: `editimgs.py <tid> <ID>` lists the stored image URLs (curl-able); public ld+json images 403 while in review.
- Shell trap: in `ssh host -- '...'` loop vars expand empty; always `ssh host -- 'bash -s' <<'EOF' ... EOF`.
- Google Photos (new user shots): background tab on photos.google.com/search/_tra_ (Recently added), `Emulation.setFocusEmulationEnabled` + `Page.setWebLifecycleState active` on YOUR tab only, download with in-page `fetch(base+'=d',{credentials:'include'})` -> base64; strip GPS with exiftool.

## Scratch
- Image edit attempts go in `job-scratch begin --persist --run-id dbz-<task>-<date>`; finish with `job-scratch finish --run-id ...` after installing winners into the Pictures folders.
