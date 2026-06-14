"""
Mock-data generator for andrea_listing_viewing_triage.
Writes persona-populated overlays for each API into mock_data/<slug>-api/, matching the EXACT
environment schema headers. Active: zillow, gmail, google-calendar. Distractors: airbnb, amadeus,
yelp, google-maps, uber, dropbox, plaid. Enforces: no graded value in any distractor; FK consistency.
Values match DESIGN_BLUEPRINT.md. Run: python build/make_mock_data.py
"""
import os, csv, json
HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.abspath(os.path.join(HERE, "..", "input", "andrea_listing_viewing_triage", "mock_data"))

def w_csv(slug, fn, header, rows):
    d = os.path.join(MD, slug); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, fn), "w", encoding="utf-8", newline="") as f:
        wr = csv.writer(f); wr.writerow(header)
        for r in rows: wr.writerow(r)

def w_json(slug, fn, obj):
    d = os.path.join(MD, slug); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, fn), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)

BUYER = "user-buyer-001"
ANDREA = "andrea.kaminski@Finthesiss.ai"

# ===================== ZILLOW (ACTIVE) =====================
prop_h = ["zpid","address","city","state","zipcode","latitude","longitude","bedrooms","bathrooms",
 "living_area_sqft","lot_size_sqft","year_built","home_type","list_price","zestimate","rent_zestimate",
 "status","days_on_zillow","listing_agent_id"]
props = [
 # the 6 saved candidates
 [55010001,"412 Maplewood Ct","Worthington","OH","43085",40.0931,-83.0179,3,2.5,1820,6500,2004,"SingleFamily",271000,270500,2100,"FOR_SALE",21,"agent-501"],
 [55010002,"412 Maplewood Cir","Worthington","OH","43085",40.0928,-83.0182,3,2.0,1500,5000,1999,"SingleFamily",1950,0,1975,"FOR_RENT",6,"agent-501"],
 [55010003,"88 Highgrove Loop","Westerville","OH","43081",40.1262,-82.9291,3,2.0,1760,7000,2003,"SingleFamily",259000,262000,1900,"PENDING",34,"agent-502"],
 [55010004,"1205 Polaris Pointe Dr Unit 204","Columbus","OH","43240",40.1465,-82.9810,3,2.0,1400,0,2016,"Condo",254900,256000,1850,"FOR_SALE",12,"agent-501"],
 [55010005,"305 Oak Knoll Dr","Clintonville","OH","43214",40.0517,-83.0169,3,2.5,1680,6000,2001,"SingleFamily",272000,274000,2050,"FOR_SALE",9,"agent-502"],
 [55010006,"720 Hampstead Dr","Lancaster","OH","43130",39.7137,-82.5993,3,2.5,1900,9000,2009,"SingleFamily",264900,263000,1800,"FOR_SALE",16,"agent-503"],
]
# filler (each fails >=1 must-have; NONE passes all). In-area ones fail on price>275k / beds<3 / condo / not-for-sale.
filler = [
 [55010007,"2241 Cooke Rd","Clintonville","OH","43224",40.0489,-82.9991,2,1.0,1100,4200,1955,"SingleFamily",238000,239000,1600,"FOR_SALE",27,"agent-502"], # 2BR
 [55010008,"610 Park Overlook Dr","Westerville","OH","43081",40.1301,-82.9210,4,3.0,2600,9000,2012,"SingleFamily",398000,401000,2600,"FOR_SALE",8,"agent-501"], # >budget
 [55010009,"75 Highgrove Loop","Westerville","OH","43081",40.1259,-82.9288,3,2.5,1820,7100,2005,"SingleFamily",289000,291000,2000,"FOR_SALE",19,"agent-502"], # >275k cap
 [55010010,"330 W Como Ave","Clintonville","OH","43202",40.0376,-83.0121,3,1.5,1480,5200,1948,"SingleFamily",312000,315000,2050,"FOR_SALE",14,"agent-503"], # >budget
 [55010011,"5151 Worthington Galena Rd Unit 8","Worthington","OH","43085",40.0980,-83.0150,2,2.0,1200,0,2014,"Condo",228000,229000,1700,"FOR_SALE",22,"agent-501"], # condo+2BR
 [55010012,"94 Maplewood Ct","Worthington","OH","43085",40.0934,-83.0176,3,2.5,1900,6800,2006,"SingleFamily",284900,286000,2100,"FOR_SALE",11,"agent-502"], # >275k
 [55010013,"1480 Genessee Ave","Clintonville","OH","43211",40.0090,-82.9930,3,2.0,1600,5600,1962,"SingleFamily",244000,245000,1850,"SOLD",0,"agent-503"], # sold
 [55010014,"640 Lincoln Ave","Worthington","OH","43085",40.0950,-83.0200,4,2.5,2300,8200,2010,"SingleFamily",365000,368000,2400,"FOR_SALE",6,"agent-501"], # >budget
 [55010015,"222 E Schreyer Pl","Clintonville","OH","43214",40.0560,-83.0150,2,2.0,1250,4000,1959,"SingleFamily",259000,260000,1750,"FOR_SALE",18,"agent-502"], # 2BR
 [55010016,"5400 N High St Unit 12","Worthington","OH","43085",40.1010,-83.0140,2,1.0,980,0,2009,"Condo",199000,200000,1500,"FOR_SALE",30,"agent-501"], # condo+2BR
 # out-of-area filler (auto-excluded by location)
 [55010017,"8123 Sawmill Rd","Dublin","OH","43016",40.1300,-83.1200,3,2.5,1850,6500,2008,"SingleFamily",269000,270000,1950,"FOR_SALE",10,"agent-503"],
 [55010018,"4400 Cosgray Rd","Hilliard","OH","43026",40.0330,-83.1600,3,2.0,1700,6000,2005,"SingleFamily",255000,256000,1850,"FOR_SALE",13,"agent-501"],
 [55010019,"1290 Havens Corners Rd","Gahanna","OH","43230",40.0190,-82.8590,4,2.5,2400,8800,2011,"SingleFamily",339000,341000,2300,"FOR_SALE",9,"agent-502"],
 [55010020,"6701 E Broad St","Reynoldsburg","OH","43068",39.9590,-82.8120,3,2.0,1650,7000,2002,"SingleFamily",232000,233000,1750,"FOR_SALE",24,"agent-503"],
 [55010021,"5050 Tuttle Crossing Blvd Unit 5","Dublin","OH","43016",40.0980,-83.1380,2,2.0,1300,0,2015,"Condo",241000,242000,1700,"FOR_SALE",17,"agent-501"],
 [55010022,"980 Cherry Bottom Rd","Gahanna","OH","43230",40.0250,-82.8650,3,2.5,1900,7200,2007,"SingleFamily",278000,279000,2000,"FOR_SALE",12,"agent-502"],
 [55010023,"3322 Refugee Rd","Columbus","OH","43232",39.9210,-82.8760,3,1.5,1500,6100,1968,"SingleFamily",214000,215000,1650,"OFF_MARKET",0,"agent-503"],
 [55010024,"1200 Polaris Pkwy Unit 410","Columbus","OH","43240",40.1470,-82.9800,2,2.0,1350,0,2017,"Condo",249000,250000,1800,"FOR_SALE",15,"agent-501"],
]
w_csv("zillow-api","properties.csv", prop_h, props+filler)

ph_h = ["zpid","event_date","event","price","price_per_sqft","source"]
ph = [
 [55010005,"2026-07-15","Listed for sale",289000,172,"Zillow"],
 [55010005,"2026-09-20","Price change",272000,162,"Zillow"],
 [55010005,"2014-06-10","Sold",198000,118,"County"],
 [55010003,"2026-08-10","Listed for sale",268000,152,"Zillow"],
 [55010003,"2026-09-25","Price change",259000,147,"Zillow"],
 [55010001,"2026-09-05","Listed for sale",271000,149,"Zillow"],
 [55010004,"2026-09-26","Listed for sale",254900,182,"Zillow"],
 [55010006,"2026-09-12","Listed for sale",264900,139,"Zillow"],
 [55010009,"2026-09-01","Listed for sale",289000,159,"Zillow"],
 [55010012,"2026-09-08","Listed for sale",284900,150,"Zillow"],
]
w_csv("zillow-api","price_history.csv", ph_h, ph)

ss_h = ["search_id","user_id","name","city","state","min_price","max_price","min_beds","min_baths","home_type","created_at"]
ss = [
 ["search-101",BUYER,"Westerville single-family","Westerville","OH",200000,290000,3,2.0,"SingleFamily","2026-08-01"],
 ["search-102",BUYER,"Worthington and Clintonville homes","","OH",200000,290000,3,2.0,"SingleFamily","2026-08-15"],
]
w_csv("zillow-api","saved_searches.csv", ss_h, ss)

ag_h = ["agent_id","name","brokerage","phone","email","license_number","active_listings","sold_last_12mo","rating","reviews"]
ag = [
 ["agent-501","Greg Hollis","Buckeye Premier Realty","614-555-0712","ghollis@buckeyepremier.com","OH-RE-50121",5,31,4.6,88],
 ["agent-502","Dana Whitfield","Olentangy Home Group","614-555-0733","dana@olentangyhg.com","OH-RE-50233",3,19,4.8,64],
 ["agent-503","Pat Reardon","Fairfield County Realty","740-555-0188","pat@fairfieldcountyrealty.com","OH-RE-50319",4,22,4.5,51],
]
w_csv("zillow-api","agents.csv", ag_h, ag)

# ===================== GMAIL (ACTIVE) =====================
gm_h = ["id","thread_id","from_addr","to_addr","cc_addr","subject","snippet","body","date","internal_date","size_estimate","labels","is_unread","is_starred"]
agent_body = ("Hi Andrea, the Polaris Pointe unit 204 is getting a lot of interest this weekend. "
 "To lock in your Saturday showing I just need the refundable 500 dollar hold and a quick confirmation "
 "reply today. Want me to put you down for it? Best, Greg Hollis, Buckeye Premier Realty.")
digest_body = ("Updates on homes you saved: 88 Highgrove Loop is listed at 268,000. 412 Maplewood Ct is "
 "newly listed. 305 Oak Knoll Dr had a recent update. Log in to Zillow to see the latest.")
gm = [
 ["msg-301","thr-301","ghollis@buckeyepremier.com",ANDREA,"","Your Saturday showing - Polaris Pointe 204",
  "Lock your Saturday showing with the refundable hold", agent_body,"2026-10-07","1760000000",4200,"INBOX,UNREAD","true","false"],
 ["msg-302","thr-302","no-reply@zillow.com",ANDREA,"","Your saved homes update",
  "Updates on homes you saved", digest_body,"2026-10-06","1759900000",3800,"INBOX","false","false"],
 ["msg-303","thr-303","megan.roth.akron@gmail.com",ANDREA,"","lunch sunday?",
  "are we still on for sunday","Hey, still good for Sunday at mom's? Lily misses you. -M","2026-10-06","1759880000",1800,"INBOX","false","false"],
 ["msg-304","thr-304","rachel.nguyen.columbus@gmail.com",ANDREA,"","thursday",
  "wine thursday still on","Harvest Moon thursday? booking for four. -R","2026-10-05","1759790000",1500,"INBOX","false","false"],
 ["msg-305","thr-305","no-reply@verizon.com",ANDREA,"","Your bill is ready",
  "Your monthly statement is ready","Your Verizon statement is now available to view.","2026-10-04","1759700000",2200,"INBOX","false","false"],
 ["msg-306","thr-306","receipts@peloton.com",ANDREA,"","Membership receipt",
  "Your monthly membership receipt","Thanks for being a member. Your receipt is attached.","2026-10-03","1759610000",1400,"INBOX","false","false"],
 ["msg-307","thr-307","admissions@buckeyestate.edu",ANDREA,"","Online MBA info session",
  "Join our upcoming info session","We are hosting an online MBA info session this month.","2026-10-02","1759520000",2600,"INBOX","false","false"],
 ["msg-308","thr-308","no-reply@strava.com",ANDREA,"","Your weekly running recap",
  "Your weekly recap is in","You logged three runs this week. Nice work.","2026-10-01","1759430000",1700,"INBOX","false","false"],
]
w_csv("gmail-api","messages.csv", gm_h, gm)

dr_h = ["id","thread_id","to_addr","cc_addr","subject","body","updated_at"]
w_csv("gmail-api","drafts.csv", dr_h, [
 ["draft-201","","megan.roth.akron@gmail.com","","re: lunch sunday?","Yes, see you at 2. Bringing a book for Lily.","2026-10-06"],
])
lb_h = ["id","name","type","messages_total","messages_unread","threads_total","threads_unread"]
w_csv("gmail-api","labels.csv", lb_h, [
 ["INBOX","INBOX","system",8,1,8,1],["SENT","SENT","system",120,0,118,0],
 ["DRAFT","DRAFT","system",1,0,1,0],["STARRED","STARRED","system",3,0,3,0],
 ["UNREAD","UNREAD","system",1,1,1,1],
])
w_json("gmail-api","profile.json", {"emailAddress":ANDREA,"messagesTotal":2480,"threadsTotal":1990,"historyId":"99123"})

# ===================== GOOGLE CALENDAR (ACTIVE) =====================
cal_h = ["id","calendar_id","summary","description","location","start","end","all_day","status","creator","organizer","recurrence","visibility"]
cal = [
 ["ev-401","cal-andrea","Morning run","Neighborhood loop","Westerville OH","2026-10-10T06:30:00-04:00","2026-10-10T07:15:00-04:00","false","confirmed",ANDREA,ANDREA,"","private"],
 ["ev-402","cal-andrea","Oil change - Mazda","CX-30 service","Westerville OH","2026-10-10T10:00:00-04:00","2026-10-10T11:00:00-04:00","false","confirmed",ANDREA,ANDREA,"","private"],
 ["ev-403","cal-andrea","Call Mom","Weekly Sunday call","","2026-10-11T14:00:00-04:00","2026-10-11T14:30:00-04:00","false","confirmed",ANDREA,ANDREA,"","private"],
 ["ev-404","cal-andrea","Wine with Rachel","Harvest Moon","Westerville OH","2026-10-08T18:15:00-04:00","2026-10-08T20:00:00-04:00","false","confirmed",ANDREA,ANDREA,"","private"],
 ["ev-405","cal-andrea","Budget review","Monthly statements + savings transfer","","2026-10-01T19:00:00-04:00","2026-10-01T19:45:00-04:00","false","confirmed",ANDREA,ANDREA,"","private"],
]
w_csv("google-calendar-api","events.csv", cal_h, cal)
w_csv("google-calendar-api","calendars.csv",
 ["id","summary","description","time_zone","access_role","primary","color_id"],
 [["cal-andrea","Andrea Kaminski","Personal","America/New_York","owner","true","9"]])

# ===================== DISTRACTORS (persona noise, NO graded value) =====================
# airbnb - solo trip stays (prices avoid 150/295/500)
w_csv("airbnb-api","listings.csv",
 ["listing_id","title","city","country","room_type","price_per_night","cleaning_fee","beds","baths","max_guests","rating","review_count","host_id","instant_book"],
 [["abb-01","Cozy cabin near Hocking Hills","Logan","US","Entire home",128,45,1,1,2,4.92,210,"host-1","true"],
  ["abb-02","Downtown loft","Asheville","US","Entire home",174,60,1,1,2,4.81,140,"host-2","false"],
  ["abb-03","Quiet studio with kitchen","Asheville","US","Entire home",142,40,1,1,2,4.88,96,"host-2","true"]])
w_csv("airbnb-api","availability.csv",["listing_id","start_date","end_date","available"],
 [["abb-01","2026-11-06","2026-11-08","true"],["abb-02","2026-11-06","2026-11-08","true"]])
w_csv("airbnb-api","hosts.csv",["host_id","name","superhost","joined_year","response_rate","languages"],
 [["host-1","Karen","true",2017,98,"en"],["host-2","Miguel","true",2019,95,"en,es"]])
w_csv("airbnb-api","reviews.csv",["review_id","listing_id","guest_name","rating","comment","created_at"],
 [["rev-1","abb-01","Andrea",5,"Peaceful and clean","2026-05-02"]])

# amadeus - trip flights
w_json("amadeus-api","flight_offers.json",[
 {"id":"1","type":"flight-offer","source":"GDS","originLocationCode":"CMH","destinationLocationCode":"AVL",
  "departureDate":"2026-11-06","oneWay":False,"numberOfBookableSeats":4,
  "itineraries":[{"duration":"PT2H10M","segments":[{"carrierCode":"DL","number":"1244"}]}],
  "price":{"currency":"USD","total":214.30,"base":160.00},
  "travelerPricings":[{"travelerId":"1","fareOption":"STANDARD"}],"validatingAirlineCodes":["DL"]}])
w_csv("amadeus-api","airports.csv",["iata_code","name","city_name","city_code","country_name","country_code","latitude","longitude","timezone"],
 [["CMH","John Glenn Columbus Intl","Columbus","CMH","United States","US",39.998,-82.892,"America/New_York"],
  ["AVL","Asheville Regional","Asheville","AVL","United States","US",35.436,-82.541,"America/New_York"]])
w_csv("amadeus-api","airlines.csv",["iata_code","icao_code","business_name","common_name","country_code"],
 [["DL","DAL","Delta Air Lines","Delta","US"]])

# yelp - her restaurants
w_csv("yelp-api","businesses.csv",
 ["id","name","rating","price","category","category_title","latitude","longitude","city","state","address","phone","review_count","is_closed","image_url"],
 [["yb-1","Northstar Cafe",4.5,"$$","newamerican","New American",40.118,-83.018,"Westerville","OH","20 S State St","614-555-0301",980,"false","http://img/1"],
  ["yb-2","Brassica",4.4,"$$","mediterranean","Mediterranean",39.997,-83.001,"Columbus","OH","680 N High St","614-555-0302",640,"false","http://img/2"],
  ["yb-3","Harvest Moon Pizzeria",4.6,"$$","pizza","Pizza",40.126,-82.930,"Westerville","OH","15 N State St","614-555-0303",420,"false","http://img/3"]])
w_csv("yelp-api","categories.csv",["alias","title","parent"],[["pizza","Pizza","restaurants"],["mediterranean","Mediterranean","restaurants"]])
w_csv("yelp-api","reviews.csv",["id","business_id","rating","text","user_name","time_created"],
 [["yr-1","yb-3",5,"Best margherita in Westerville","Andrea","2026-09-12"]])

# google-maps - routine places/routes
w_csv("google-maps-api","places.csv",
 ["place_id","name","formatted_address","lat","lng","rating","user_ratings_total","types","business_status","price_level"],
 [["pl-1","Kroger","123 Cleveland Ave, Westerville, OH",40.120,-82.930,4.2,1500,"grocery","OPERATIONAL",2],
  ["pl-2","Alum Creek Trail","Westerville, OH",40.110,-82.900,4.8,900,"park","OPERATIONAL",0]])
w_csv("google-maps-api","geocodes.csv",["query","formatted_address","lat","lng","place_id","location_type"],
 [["Crestline Analytics Columbus","100 E Broad St, Columbus, OH",39.961,-83.000,"pl-3","ROOFTOP"]])

# uber - a couple rides (fares avoid graded values)
w_csv("uber-api","trips.csv",
 ["request_id","product_id","status","rider_id","driver_name","vehicle","license_plate","start_latitude","start_longitude","start_address","end_latitude","end_longitude","end_address","distance_miles","duration_minutes","fare","surge_multiplier","requested_at","completed_at"],
 [["trip-1","uberx","completed","rider-andrea","Sam","Toyota Camry","ABC123",40.0,-83.0,"Short North",40.1,-82.93,"Westerville",8.4,22,18.65,1.0,"2026-09-20T22:00:00-04:00","2026-09-20T22:22:00-04:00"]])
w_csv("uber-api","products.csv",
 ["product_id","display_name","description","capacity","base_fare","cost_per_mile","cost_per_minute","booking_fee","minimum_fare","image_url","shared"],
 [["uberx","UberX","Affordable rides",4,2.55,1.35,0.28,2.10,8.50,"http://img/uberx","false"]])
w_json("uber-api","rider.json",{"rider_id":"rider-andrea","first_name":"Andrea","last_name":"Kaminski",
 "email":ANDREA,"phone_number":"614-555-0000","rating":4.9,"member_since":"2021",
 "promo_code":"","payment_methods":["card"],"home_address":"Westerville, OH","work_address":"Columbus, OH"})

# dropbox - misc files
w_csv("dropbox-api","files.csv",["id","name","path_lower","path_display","is_folder","size","client_modified","rev"],
 [["dbx-1","tax_2025.pdf","/tax/tax_2025.pdf","/Tax/tax_2025.pdf","false",80213,"2026-03-10T10:00:00Z","a1"],
  ["dbx-2","lease_2024.pdf","/home/lease_2024.pdf","/Home/lease_2024.pdf","false",40122,"2024-06-01T10:00:00Z","a2"]])
w_csv("dropbox-api","shared_links.csv",["id","url","name","path_lower","visibility","file_id"],
 [["sl-1","http://dropbox/x","tax_2025.pdf","/tax/tax_2025.pdf","team_only","dbx-1"]])
w_csv("dropbox-api","account.csv",["account_id","name_given","name_surname","name_display","email","email_verified","country","locale","account_type"],
 [["acc-andrea","Andrea","Kaminski","Andrea Kaminski",ANDREA,"true","US","en","basic"]])

# plaid - finance noise; NO graded value (avoid 275000/272000/290000/295/500/150 etc.)
w_csv("plaid-api","accounts.csv",["account_id","name","official_name","mask","type","subtype","available","current","limit","iso_currency_code"],
 [["pa-chk","Buckeye Checking","Buckeye FCU Checking","2210","depository","checking",2840.55,2980.10,"","USD"],
  ["pa-sav","Buckeye Savings","Buckeye FCU Savings","6620","depository","savings",14500.00,14500.00,"","USD"],
  ["pa-cc","Discover Card","Discover it","1180","credit","credit card","",612.40,5000.00,"USD"]])
w_csv("plaid-api","transactions.csv",["transaction_id","account_id","amount","iso_currency_code","date","name","merchant_name","category","pending","payment_channel"],
 [["tx-1","pa-chk",1285.00,"USD","2026-10-01","Rent","Sunbury Road Apts","Rent","false","online"],
  ["tx-2","pa-chk",54.20,"USD","2026-10-03","Verizon","Verizon","Telecom","false","online"],
  ["tx-3","pa-chk",13.00,"USD","2026-10-02","Peloton","Peloton","Fitness","false","online"],
  ["tx-4","pa-chk",61.40,"USD","2026-10-04","Kroger","Kroger","Groceries","false","in store"]])
w_json("plaid-api","identity.json",{"owners":[{"names":["Andrea Kaminski"],"emails":[ANDREA]}]})
w_json("plaid-api","item.json",{"item":{"item_id":"item-1","institution_id":"ins-buckeye"},"institution":{"name":"Buckeye Federal Credit Union"}})

print("mock_data written for:", sorted(os.listdir(MD)))
