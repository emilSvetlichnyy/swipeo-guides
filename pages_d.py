from _src import *

PAGES = []
D = dict(group="guides", checked="27 Nov 2026", iso="2026-11-27")


def add(**kw):
    PAGES.append({**D, **kw})


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "\n".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="table-scroll"><table><thead><tr>{h}</tr></thead><tbody>\n{r}\n</tbody></table></div>'


NOTE = "<p>We make Swipeo, so weigh our row accordingly. Other rows only repeat what App Store listings say (Slidebox checked 23 Nov 2026, the rest 27 Nov 2026); we did not test those apps.</p>"
SWIPEO_ROW = ["Swipeo", "iPhone and iPad", "Swipe or tap, undo, in-app trash with restore, duplicate groups (not AI), months and albums, storage statistics", "Free with a daily limit; Premium weekly or yearly"]
PIXTIDE_ROW = ["Pixtide Swipe", "iPhone (iPad not listed)", "Keep, delete or later; undo; review before confirming; browse by month, year or category", "Free; one-time Pro purchase, no subscription"]
ODOA_ROW = ["Odoa", "iPhone (iPad not listed)", "Swipe, undo, review pile, duplicates, months, albums", "Free with in-app purchases"]
CLEVER_ROW = ["Clever Cleaner", "iPhone (iPad in compatibility mode)", "Swipe mode, AI grouping of duplicate and similar photos, large videos, screenshots", "Free with daily limits; weekly or lifetime purchase"]
SWIPEWIPE_ROW = ["Swipewipe", "Check the listing", "Swipe right to keep, left to delete; On This Day; month by month", "Free with in-app purchases"]
SLIDEBOX_ROW = ["Slidebox", "Check the listing", "Swipe to delete, undo, album sorting, compare similar photos", "Free with subscription or one-time purchase"]
HEAD = ["App", "Devices", "What the listing says", "Price model"]

SHOTS = '<h2>Screenshots</h2><div class="shots">' + "".join(
    f'<img src="../../assets/swipeo-{n}.jpg" width="600" height="1303" loading="lazy" alt="{a}">'
    for n, a in [
        ("swipe", "Swipeo swipe screen with keep, delete and undo buttons"),
        ("duplicates", "Swipeo duplicate group with a marked best photo and the others selected"),
        ("home", "Swipeo home screen with duplicates, screenshots, large videos, recents and on this day"),
        ("freed", "Swipeo summary screen showing space freed after a cleanup"),
    ]
) + '</div><p class="meta">App Store screenshots with sample data. The amount of space you free depends on your library.</p>'

add(
    slug="swipeo-photo-cleaner-app",
    title="What Is Swipeo? Swipe Photo Cleaner for iPhone and iPad",
    description="Swipeo is an iPhone and iPad app: swipe to keep or delete photos and videos, undo, restore from an in-app trash, review duplicates and see storage statistics.",
    h1="What is Swipeo?",
    lead="A photo and video cleaner for iPhone and iPad: you decide with a swipe, and deleted items wait in a trash first.",
    answer="<strong>Swipeo: Swipe to Delete Photos</strong> is an app for <strong>iPhone and iPad</strong>. You <strong>swipe or tap to keep or delete</strong>, can <strong>undo</strong>, and <strong>restore from the in-app trash</strong> before anything moves to Recently Deleted. It also shows <strong>duplicate groups</strong> and <strong>storage statistics</strong>. Photos are <strong>processed on the device</strong> and are not uploaded to Swipeo's servers.",
    body="<h2>Features</h2>" + table(["Feature", "What you get"], [
        ["Swipe review", "Photos and videos one card at a time; swipe or tap; undo"],
        ["In-app trash", "Restore, delete one or delete all; emptying it moves items to Recently Deleted in Photos"],
        ["Review sets", "Screenshots, recent, selfies, bursts, Live Photos, large videos, random, on this day"],
        ["Months and albums", "Clean one month or one album at a time"],
        ["Duplicates", "Groups with a Best badge; sort by newest, oldest or largest; not AI"],
        ["Statistics", "Storage overview, media types, monthly cleanup progress"],
        ["Devices", "iPhone and iPad, iOS / iPadOS 18.4 or later"],
        ["Languages", "English, Russian, Spanish, French, German, Italian, Chinese, Japanese, Korean"],
    ]) + """<h2>Privacy</h2>
<p>Swipeo works with the system Photos library on your device and does not upload your photos to its own servers. The app uses analytics and subscription services. If an original is stored only in iCloud, iOS may download it so it can be shown. See the App Privacy section of the App Store listing and the <a href="https://emilsvetlichnyy.app/swipeclean-privacy/">privacy policy</a>.</p>
<h2>Price</h2>
<p>Free to download. The free version has a daily limit on deletions, including one duplicate group a day. Premium, weekly or yearly, removes the limit. Current prices are on the App Store listing.</p>
<h2>What it does not do</h2>
<p>No AI detection of blurry or similar photos, no cloud storage and no sync of its own. With iCloud Photos on, deleting a photo also deletes it from iCloud.</p>""",
    after=SHOTS,
    faqs=[
        ("Does Swipeo work on iPad?", "Yes. It runs on iPhone and iPad with iOS or iPadOS 18.4 or later."),
        ("Does Swipeo upload my photos?", "It does not upload your photos to its own servers. Cleanup runs on the device. The app uses analytics and subscription services."),
        ("Can I undo a swipe?", "Yes. Use undo during a session, or restore the item from Swipeo's trash before you empty it."),
        ("Is Swipeo free?", "It is free to download with a daily limit on deletions. Premium removes the limit."),
        ("Does Swipeo use AI to find duplicates?", "No. It groups duplicates by type, resolution and capture time."),
    ],
    sources=[APPSTORE_SWIPEO_US, APPLE_DELETE],
    related=["best-swipe-photo-cleaner-apps-iphone", "swipeo-vs-slidebox", "are-photo-cleaner-apps-safe"],
    swipeo=SW_SWIPE,
)






# Merged 07 Dec 2026 into guides/best-swipe-photo-cleaner-apps-iphone (old URLs redirect there)
REDIRECTS = {f"guides/{s}": "guides/best-swipe-photo-cleaner-apps-iphone" for s in [
    "swipewipe-alternatives", "slidebox-alternatives", "photo-cleaner-no-cloud-upload", "tinder-style-photo-cleaner-iphone"]}

PRIVACY_TABLE = table(["App", "What the listing says about photos", "App Privacy label (summary)"], [
    ["Swipeo", "Cleanup runs on device; no cloud upload", "Data not linked to you: identifiers, usage data, diagnostics"],
    ["Odoa", "Works on your iPhone; photos are never uploaded to their servers", "Data not linked to you: purchases, usage data, identifiers, diagnostics"],
    ["Pixtide Swipe", "Your photo library never leaves your phone", "Includes data linked to you, among it purchases, identifiers and usage data"],
    ["Clever Cleaner", "Everything is processed locally; photos and videos stay on your device", "Includes identifiers used to track you"],
])
