# Week Tue 29 Dec 2026 to Mon 4 Jan 2027. Times are UK (GMT, +00:00).
# Hooks, headlines and angles checked against weeks/2026-10-27 to 2026-12-22 in the repo: no repeats.
# Live stock (HubSpot Live, 28 Dec): Owl Cote Byre, 22 Merse Avenue, 17 St Mary's Place, 1 Dee Avenue, The Park, Malin,
# Stable Cottage. Under Offer: 8 Glen Road (Poets Corner, under offer 8 Dec), 3 Main Road, 22 Woodlands Crescent.
# compass-estates.co.uk could not be fetched this run, so listing facts come from HubSpot and captions approved in recent weeks.
# 13 posts: post 11 (Stable Cottage) dropped on Dunc's instruction, as no photo of the right property was available.
# Post 01 moved from 08:00 to 17:00 on 29 Dec, as approval came after 08:00.
# No referral posts: the £250 offer required instruction before Christmas, and none may run after 24 Dec.
import os
VAL_FB = "duncanure.co.uk/valuation?utm_source=facebook"
SELLER_FB = "Selling? See what yours is worth at " + VAL_FB
SELLER_IG = "Selling? See what yours is worth. Valuation link in bio."
SITE = "https://www.compass-estates.co.uk/property/"
STOCK = os.environ.get('CS_STOCK', '')

NY = "Happy New Year.\n\nThank you for following along in 2026, and to everyone who bought or sold with me this year. Whatever 2027 has in store for you, I hope it is a good one.\n\nDuncan"

POSTS = [
 dict(id="01", slot="2026-12-29T17:00:00+00:00", kind="listing", tpl="HERO",
  photo="park-lawn.jpg", pos="center 55%", town="DUNDRENNAN",
  headline="Looking back at the house from the lawn", hfs=70,
  sub="The Park, near Kirkcudbright",
  price="£525,000",
  hook="Walk to the far end of the lawn at The Park, turn round, and this is the view back to the house.",
  body="The garden is large and mature, and the house sits in its own private grounds on the edge of Dundrennan, with open pasture beyond.\n\nInside, it has been refurbished throughout, with a new kitchen and utility room, four bedrooms and three bathrooms, a lounge, a separate sitting room, a media room and an office. The balcony wraps around the house.\n\nOffers over £525,000.",
  url=SITE+"679/4-bed-detached-house-for-sale-the-park-dundrennan-kirkcudbright/",
  ctax="G", tags="#Dundrennan #Kirkcudbright #DumfriesandGalloway",
  alt="The Park, Dundrennan: the house seen across its lawn and mature garden. Offers over £525,000."),

 dict(id="02", slot="2026-12-29T13:00:00+00:00", kind="seller", tpl="SELLER_LIGHT", sphoto="d-7638.jpg", pos="center 40%",
  eyebrow="SELLING IN SCOTLAND",
  headline="Selling and buying? Get the order right",
  strip=[("Sell first","The strongest position"),("Buy first","Needs savings or bridging"),("Both","Line up the entry dates")], strip_fs=42,
  hook="Moving in 2027 means selling one home and buying another. Which should come first?",
  body="In Scotland, it usually pays to get your own sale moving first.\n\n1. Sell first. With your home under offer, or at least on the market, sellers take your offer far more seriously than one that depends on a sale you have not started.\n2. Buy first. It can work if you have the savings, or your lender agrees bridging finance, but it carries more risk.\n3. Both at once. The aim is to line up the date of entry on your sale with the one on your purchase, so you move in one go.\n\nI talk this through with every seller at the valuation, before anything goes on the market.",
  url=None, ctax=None, tags="#DumfriesandGalloway #SellingInScotland #MovingHome",
  alt="Selling in Scotland: selling and buying, get the order right. Sell first, buy first, or line up both entry dates."),

 dict(id="03", slot="2026-12-30T08:00:00+00:00", kind="listing", tpl="LIGHT",
  photo="owl-bay.jpg", pos="center 50%", town="CARRICK SHORE",
  headline="More walks by the sea in 2027",
  spec=[("3","BEDROOMS"),("2","EN SUITES"),("1","BALCONY"),("C","EPC")],
  price="£495,000",
  hook="Is more time by the sea on your list for 2027? This is the stretch of coast around Owl Cote Byre.",
  body="The house is a stone byre near Gatehouse of Fleet, converted in 2003, and the beach at Carrick Shore is a short walk away.\n\nUpstairs, the living space opens onto a balcony looking out over Fleet Bay, with a solid fuel stove for winter evenings. Downstairs are two en suite bedrooms, the main one with its own door to the walled garden, and there is a third bedroom upstairs.\n\nOffers over £495,000.",
  url=SITE+"1789/3-bed-detached-house-for-sale-owl-cote-byre-carrick-shore-gatehouse-of-fleet/",
  ctax=None, rv="Rateable value: £4,600, effective from 1 April 2026.",
  tags="#CarrickShore #GatehouseofFleet #DumfriesandGalloway",
  alt="The coast at Carrick Shore from the air, around Owl Cote Byre. Offers over £495,000."),

 dict(id="04", slot="2026-12-30T13:00:00+00:00", kind="seller", tpl="STAT3",
  photo="glen-front.jpg", pos="center 55%", eyebrow="UNDER OFFER IN PALNACKIE",
  headline="Poets Corner found its buyer in December",
  stats=[("December","Offer agreed"),("Winter","Buyers still looking"),("Full","Marketing package")],
  closing="Buyers do not stop for winter.",
  hook="Poets Corner in Palnackie went under offer in December.",
  body="Plenty of sellers assume nobody looks at houses in the run-up to Christmas. The buyers who are looking in December tend to be serious about it.\n\nPoets Corner had the same package every home I sell gets: professional photography, floor plans, a branded video tour, drone footage, and Rightmove, Zoopla and OnTheMarket from day one. That kept it in front of buyers right through the darker weeks.\n\nThinking of selling in the new year? Start with a realistic figure.",
  url=None, ctax=None, tags="#Palnackie #Dalbeattie #DumfriesandGalloway",
  alt="Poets Corner, Palnackie: now under offer. Buyers do not stop for winter.",
  check="HubSpot shows 8 Glen Road moving to Under Offer on 8 December. Confirm you are happy to announce it."),

 dict(id="05", slot="2026-12-31T08:00:00+00:00", kind="listing", tpl="T1",
  photo="stm-town.jpg", town="KIRKCUDBRIGHT",
  headline="Hogmanay, a short walk from home",
  spec=[("2","BEDROOMS"),("1","BALCONY"),("2","WCS"),("B","COUNCIL TAX")],
  price="£160,000",
  hook="Seeing in the new year in Kirkcudbright tonight? From 17 St Mary's Place, the town centre is a short walk, so nobody has to drive home.",
  body="It is a two bedroom terraced house on a quiet street in Townend. Downstairs there is a reception room with a period fireplace, a refitted kitchen with a breakfast bar, and a separate WC.\n\nThe master bedroom has its own dressing room and a private balcony, and the shower room is at the top of the house.\n\nThe Home Report values it at £180,000. Offers over £160,000.",
  url=SITE+"710/2-bed-terraced-house-for-sale-st-marys-place-townend-kirkcudbright/",
  ctax="B", tags="#Kirkcudbright #Hogmanay #DumfriesandGalloway",
  alt="Kirkcudbright from the air, the town around 17 St Mary's Place. Offers over £160,000."),

 dict(id="06", slot="2026-12-31T13:00:00+00:00", kind="seller", tpl="SPLIT", sphoto="d-7683.jpg", pos="center 50%",
  eyebrow="FOR LANDLORDS",
  headline="Selling a let property in 2027?",
  strip=[("Tenant in","Sell to another landlord"),("Vacant","Sell to any buyer"),("Either way","Take advice before notice")],
  sub="Your solicitor or letting agent advises on notice.",
  hook="Thinking of selling a rented flat or house this year? There are two ways to do it.",
  body="1. With the tenant in place. The home is sold to another landlord, the tenancy carries on, and your rental income does not stop while it is on the market.\n2. With vacant possession. More buyers can consider it, including people who want to live there, but the tenant has to leave first.\n\nIn Scotland, the grounds and notice periods for ending a private residential tenancy are set by law. Take advice from your solicitor or letting agent before you serve any notice, and talk to me about which route is likely to get you the better result.",
  url=None, ctax=None, tags="#DumfriesandGalloway #Landlords #SellingInScotland",
  alt="For landlords: selling a let property in 2027. Sell with the tenant in place, or with vacant possession."),

 dict(id="07", slot="2027-01-01T08:00:00+00:00", kind="brand", tpl="GREETING",
  headline="Happy New Year", sub="From Duncan at Compass Estates",
  fb=NY, ig=NY,
  alt="Happy New Year from Duncan at Compass Estates."),

 dict(id="08", slot="2027-01-01T13:00:00+00:00", kind="listing", tpl="FEATURES",
  photo="merse-river.jpg", pos="center 50%", town="KIRKCUDBRIGHT",
  headline="A New Year's Day walk from the door",
  features=["The river and harbour within easy reach","Three bedrooms, all on one level","Heat pump and solar panels fitted"],
  price="£180,000",
  hook="Going out for a New Year's Day walk this afternoon? From 22 Merse Avenue, the river and the harbour are within easy reach.",
  body="This is Kirkcudbright from above the bungalow, looking out towards the estuary.\n\nBack at the house, everything is on one level: three bedrooms, a living room with a fireplace, a fitted kitchen and an updated shower room, all off a central hall. It sits on a corner plot with a driveway and lawn on two sides.\n\nOffers over £180,000.",
  url=SITE+"781/3-bed-semi-detached-house-for-sale-merse-avenue-kirkcudbright/",
  ctax="B", tags="#Kirkcudbright #Bungalow #DumfriesandGalloway",
  alt="Kirkcudbright from the air above 22 Merse Avenue, looking towards the estuary. Offers over £180,000."),

 dict(id="09", slot="2027-01-02T08:00:00+00:00", kind="listing", tpl="FIGURE",
  photo="malin-front.jpg", pos="center 40%", town="DUMFRIES",
  headline="Room for everyone when the family visits",
  figure="3 floors", figure_label="Four bedrooms, two receptions and a home office",
  price="£230,000",
  hook="Family still staying after New Year? At Malin, there is room for everyone, and a door for everyone to close.",
  body="The house is set over three floors on Glencaple Road, a few minutes from Dumfries, with four bedrooms, two reception rooms, a ground floor WC and a fifth room that works as a home office.\n\nThere are original fireplaces and high ceilings, a secure garden, a detached timber garage and workshop, and a generous driveway, so visitors are not hunting for somewhere to park.\n\nThe Home Report values it at £240,000. Offers over £230,000.",
  url=SITE+"685/4-bed-semi-detached-house-for-sale-malin-glencaple-road-dumfries/",
  ctax="E", tags="#Dumfries #FamilyHome #DumfriesandGalloway",
  alt="Malin, Glencaple Road, Dumfries: the front of the house and the driveway. Offers over £230,000.",
  check="Still the only Malin photo on file, so this reuses the front shot again. Send me two or three more (living room, garden, workshop) and I will use them from next week."),

 dict(id="10", slot="2027-01-02T13:00:00+00:00", kind="seller", tpl="SELLER", sphoto="d-7593.jpg", pos="center 50%",
  eyebrow="FREE VALUATION",
  headline="A spring launch starts in January",
  strip=[("January","Valuation and a plan"),("February","Home Report and photos"),("Spring","On the market")], strip_fs=42,
  hook="Want your home on the market in the spring? The work starts this month.",
  body="Here is how the next few months could look.\n\n1. January: I value your home, and we agree a price and a launch date.\n2. February: your Home Report is done, timed so it is no more than 12 weeks old at launch, and the photos, drone and video are booked for a good-weather day.\n3. Spring: your home goes live on Rightmove, Zoopla and OnTheMarket, with everything ready from the first day.\n\nStarting now means nothing is rushed, and you choose the moment.",
  url=None, ctax=None, tags="#DumfriesandGalloway #FreeValuation #SellingInScotland",
  alt="Free valuation: a spring launch starts in January. Valuation in January, Home Report and photos in February, on the market in spring."),

 dict(id="12", slot="2027-01-03T13:00:00+00:00", kind="seller", tpl="STAT3",
  photo=os.path.join(STOCK, "d-7681.jpg"), pos="center 60%", eyebrow="WHERE BUYERS LOOK",
  headline="All three portals, from the first day",
  stats=[("Rightmove","Day one"),("Zoopla","Day one"),("OnTheMarket","Day one")],
  closing="Seen where buyers search.",
  hook="Where will buyers look for their next home this year? For most of them, Rightmove is the first place.",
  body="Not every agent in Dumfries & Galloway puts homes on Rightmove. I put every home I sell on Rightmove, Zoopla and OnTheMarket from the day it launches.\n\nOn top of that, it goes out across my social media, with professional photography, floor plans, a branded video tour and drone footage. Buyers who are searching find it, and people who were not looking yet see it too.\n\nIt is all part of the standard package, whatever the price of your home.",
  url=None, ctax=None, tags="#DumfriesandGalloway #Rightmove #EstateAgent",
  alt="Where buyers look: Rightmove, Zoopla and OnTheMarket, all from the first day."),

 dict(id="13", slot="2027-01-04T08:00:00+00:00", kind="listing", tpl="LIGHT",
  photo="dee-front.jpg", pos="center 55%", town="CASTLE DOUGLAS",
  headline="Your own front door in 2027",
  spec=[("3","DOUBLE BEDROOMS"),("1","DRIVEWAY"),("2","GARDENS"),("A","COUNCIL TAX")],
  price="£110,000",
  hook="Renting in Castle Douglas and ready for a place of your own? Start with a three bedroom semi that has a gate straight onto the park.",
  body="It is a three bedroom semi on a quiet street, and every bedroom is a large double. The living room looks out over the park, and the kitchen has oak units and a built-in double oven.\n\nThere is a driveway at the front and gardens front and back, and the town centre is a short walk away.\n\nOffers over £110,000.",
  url=SITE+"719/3-bed-semi-detached-house-for-sale-dee-avenue-castle-douglas/",
  ctax="A", tags="#CastleDouglas #FirstHome #DumfriesandGalloway",
  alt="1 Dee Avenue, Castle Douglas: the front of the house, facing the green. Offers over £110,000."),

 dict(id="14", slot="2027-01-04T13:00:00+00:00", kind="seller", tpl="SELLER_LIGHT", sphoto="d-7861.jpg", pos="center 45%",
  eyebrow="FREE VALUATION",
  headline="First week back? Start with the figure",
  strip=[("About an hour","At a time to suit you"),("In writing","With the recent sales"),("Free","And no obligation")], strip_fs=40,
  hook="First Monday of 2027. If moving is somewhere on this year's list, what is the first thing to do?",
  body="Find out what your home is worth today. Everything else, the timing, the Home Report, the budget for your next place, follows from that figure.\n\nI come to you, look round your home, and send you a realistic figure in writing, with the recent sales nearby that it is based on. A figure to plan around, not one designed to win your business.\n\nIt is free, and there is no obligation to go ahead.",
  url=None, ctax=None, tags="#DumfriesandGalloway #FreeValuation #SellingInScotland",
  alt="Free valuation: first week back? Start with the figure. About an hour, in writing, free."),
]
