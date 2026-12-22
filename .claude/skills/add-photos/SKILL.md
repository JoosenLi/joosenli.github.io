---
name: add-photos
description: Add photos to the homepage photo walls (Lens, Roads, Kitchen, Running). Use when the user sends photos, or names a folder of photos, to put on their website, even with only a few words such as a dish or place name.
---

# Add photos to the website

1. **Find the files.** Use the attached files' saved paths, or the folder the user names.
2. **Choose the wall.** `lens` (scenery, nature), `travel` (the Roads wall: trips, cities, people), `kitchen` (home cooking), `run` (running). Use the user's choice if they gave one.
3. **Write the caption.** Look at each photo. The label is a short English title in Title Case; translate the user's own words when they gave any (豉油鸡 → "Soy Sauce Chicken"). The location is "Home Kitchen" for the kitchen wall, otherwise "City, Country", ending with the country name exactly as in the `data-label` pins in `_pages/about.md`, so that the photo joins that country's album. Take the place from the user or the photo's GPS data. If neither gives it, ask; never guess a place.
4. **Check the background for private details** before publishing: ID or transport cards, addresses, documents, screens. Blur only that area in a temporary copy, use the copy, and tell the user.
5. **Add each photo** (needs Python with Pillow, plus `pillow-heif` for .heic files):

   ```bash
   python3 .claude/skills/add-photos/add_photo.py kitchen "Soy Sauce Chicken" "Home Kitchen" /path/to/photo.jpg
   ```

   It resizes to 1600px, removes all metadata including GPS, picks the next number and adds the line to `_data/galleries.yml`. Add `--cover` only if the user wants the photo as a Life Dashboard background.
6. **Check** `git diff _data/galleries.yml`, and look at the new files.
7. **Commit and push.** The live site is built from `main`. The owner has approved publishing photo updates there directly, without asking each time.
8. **Reply** with each photo's wall, title and location, so the user can correct them.
