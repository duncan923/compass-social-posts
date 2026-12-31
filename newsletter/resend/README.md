# Sending through Resend

Since 2 December 2026 ALL marketing email (the Your Compass Guide newsletter on Tuesdays, the valuation email on Thursdays and anything else sent to the list) goes through Resend. Never create, clone or send a HubSpot marketing email: HubSpot credits ran out after one send, and the old HubSpot master template is retired. HubSpot stays the CRM (contacts, deals, list 20 as the subscriber source).

## Account facts
- Resend team: theportfoliobrokers (free Marketing plan: up to 1,000 contacts, unlimited broadcasts).
- Sending domain: news.duncanure.co.uk (id 4293cf9a-4d96-4059-a12e-eaa42b0ab2ad), region eu-west-1, verified. Open and click tracking on, tracking subdomain track.news.duncanure.co.uk. DNS lives at 123-reg (duncanure.co.uk).
- From: `Duncan Ure <duncan@news.duncanure.co.uk>`. Reply-to: `duncan@compass-estates.co.uk`.
- Segment: "Your Compass Guide subscribers", id `a64e3e02-9c5d-4ccf-b593-9bbdb3f566d3` (414 contacts imported 2 Dec 2026 from HubSpot list 20).
- Suppression list holds HubSpot list 23 (Mailchimp unsubscribes) plus Bryan Gray, Stewart Venner and Elaine Brown. Never remove suppressions.
- Images are served from duncanure.co.uk/images/email/ (logo, headshot), not HubSpot.

## Building an email
1. Write a spec JSON (see the docstring in `build.py`; `sent/2026-12-03-valuation.json` is a valuation example).
2. `python3 newsletter/resend/build.py spec.json out.html`. The script fails if placeholders remain, the unsubscribe link is missing, or an em or en dash appears.
3. Render it with Playwright and look at it before creating the broadcast.
4. Create the broadcast with the Resend connector: create-broadcast with segmentId above, from and replyTo above, subject, previewText, html (the built file) and a plain text version that ends with the Edinburgh address and `Unsubscribe: {{{RESEND_UNSUBSCRIBE_URL}}}`.
5. Save the spec and html in `sent/` and log the broadcast id in `newsletter/log.json` as `resend_broadcast_id`.

## Keeping the list in sync
New subscribers still land in HubSpot list 20. Before each send, compare list 20 with the Resend segment and create only the contacts that are missing from Resend (never update existing Resend contacts, so Resend unsubscribes are never overwritten). Skip anyone in HubSpot list 23 and the three named do-not-contact people.

## New listing email
One property, one email, built when a listing goes live. It goes to the same segment, from the same address, and is left in Resend as a draft for Duncan to approve.

1. Only build it for a property that is live on compass-estates.co.uk (its listing page returns 200). Take the price, details and image from that page and from the listing copy already written for it. Never invent features. Never state a price against the Home Report value unless the price is below it.
2. Check list-broadcasts first. If a broadcast named "New on the market, [address]" already exists, stop and say so.
3. Copy `listing-example.json` and fill it in. Keep `"masthead": "New on the market"`, `"strapline": "Just listed with Compass Estates"` and `"issue_line": null`, so the email does not carry the newsletter's name. Blocks, in order: address as the eyebrow with the headline; the main photo linked to the listing; the price in bold and two or three sentences cut down from the listing copy; a "View the full listing" button; divider; "Thinking of selling something similar?" with a "Book your free valuation" button to https://duncanure.co.uk/valuation. Leave Refer a Friend out unless Duncan confirms an offer is running.
4. Build, render and check as for any other email (step 2 and 3 above), and check every link returns 200.
5. create-broadcast with name "New on the market, [address]", the segment, from and replyTo above, subject, previewText, html and a plain text version with the same ending as the newsletter. Stop there. Never call send-broadcast for a listing email unless Duncan gives the send time himself. Keep clear of Tuesday and Thursday at 08:00, when the newsletter and valuation email go out.
6. Never add a listing email to `newsletter/log.json`. The newsletter picks its featured listing from that log, and a newly listed home should still take the feature slot the following Tuesday. The list sync is not needed here either; the two weekly runs keep the segment current.
