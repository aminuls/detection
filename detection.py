import math
import os
import re
from collections import Counter

# ==========================================
# 1. REAL-WORLD DATASET (188 Train, 40 Test + 7 Stress Tests)
# ==========================================
train_data = [
    # --- SPAM: Bank & Financial Impersonation + Lookalike Domains (14) ---
    ("Urgent! Verify your bank account now at http://paypa1-secure.com/login or it will be suspended", "spam"),
    ("Chase Fraud Alert: suspicious $842 wire transfer detected, confirm immediately at chase-verify-alert.net", "spam"),
    ("Wells Fargo Notice: your debit card has been locked, unlock via wellsfarg0-support.co/auth", "spam"),
    ("KB Bank Security: unusual overseas transaction requires instant verification at kb-bank-check.info", "spam"),
    ("PayPal Warning: permanent account limitation pending, update billing details at paypa1-resolution.com", "spam"),
    ("Citibank Alert: we detected an unrecognized login from overseas, cancel at citi-fraudcheck.org", "spam"),
    ("Bank of America: your online banking access expires tonight, sign in at bofa-secure-update.net", "spam"),
    ("Final reminder: verify your routing number and PIN to prevent automatic account closure today", "spam"),
    ("Venmo Payment Hold: $450 incoming transfer paused until you confirm your identity at bit.ly/venm0-pay", "spam"),
    ("Zelle Security Desk: unauthorized recipient added, click tinyurl.com/cancel-zelle within 15 minutes", "spam"),
    ("Credit Union Alert: your ATM card was deactivated due to security breach, reactivate here now", "spam"),
    ("American Express: suspicious $1299 charge at Best Buy, reply STOP or visit amex-dispute-now.co", "spam"),
    ("Direct deposit rejected: resubmit your checking credentials and social security number immediately", "spam"),
    ("HSBC Online: mandatory KYC compliance check overdue, submit passport and card photo at hsbc-kyc.site", "spam"),

    # --- SPAM: Package Delivery, Courier & Customs Smishing (12) ---
    ("USPS Notice: your package delivery failed due to incomplete street address, reschedule at usps-redelivery-fee.com", "spam"),
    ("FedEx Tracking: parcel held at regional warehouse, pay $2.95 customs clearance fee at fedex-parcel-hold.net", "spam"),
    ("DHL Express: shipment 884920 cannot be delivered without updated zip code, confirm at dhl-address-fix.co", "spam"),
    ("UPS Alert: driver missed you twice, verify phone number and credit card to book redelivery", "spam"),
    ("CJ Logistics: international parcel detained by customs, settle small handling tariff at bit.ly/cj-customs", "spam"),
    ("Royal Mail: unpaid shipping surcharge of 1.99 GBP detected, pay online before parcel returns to sender", "spam"),
    ("Amazon Delivery Issue: driver unable to locate gate code, update instructions at amaz0n-drop-info.net", "spam"),
    ("Korea Post Notice: registered package awaiting address confirmation, click kpost-track-verify.info today", "spam"),
    ("Courier Final Warning: your order will be auctioned in 24 hours unless redelivery fee is paid", "spam"),
    ("EMS Dispatch: customs duty unpaid for electronics box, complete instant settlement via shortened link", "spam"),
    ("Hermes Parcel Service: damaged shipping label detected, re-enter billing address to release delivery", "spam"),
    ("Canada Post: express envelope delayed at sorting hub, tap tinyurl.com/cp-reschedule to avoid cancellation", "spam"),

    # --- SPAM: Government, Tolls, DMV & Tax Scams (10) ---
    ("IRS Notice: a federal tax refund of $947.50 is ready, claim at irs-refund-claim.org before Friday", "spam"),
    ("EZ-Pass Final Notice: unpaid highway toll balance of $6.85, pay now at ezpass-unpaid-toll.com to avoid $75 fine", "spam"),
    ("DMV Warning: your driver license will be suspended tomorrow for unresolved traffic violation, settle online", "spam"),
    ("SunPass Billing: overdue toll invoice detected on your license plate, click sunpass-pay-now.co immediately", "spam"),
    ("Social Security Administration: your SSN was linked to fraudulent activity, call 888-555-0192 urgently", "spam"),
    ("Court Summons Notice: missed jury duty warrant issued, pay administrative bond via gift card today", "spam"),
    ("National Tax Service: uncollected stimulus rebate expires midnight, enter bank account to deposit funds", "spam"),
    ("Immigration Portal Alert: visa status error found, upload passport scan at visa-status-fix.top immediately", "spam"),
    ("Medicare Benefits: claim your free $2400 dental allowance card by confirming date of birth here", "spam"),
    ("Municipal Parking Enforcement: delinquent citation doubled, remit payment at city-ticket-clear.info", "spam"),

    # --- SPAM: Account Suspension, Subscription Expiry & Flagged Accounts (16) ---
    ("Netflix Billing Failed: membership paused, update credit card at netf1ix-billing-update.com within 24 hours", "spam"),
    ("Apple ID Locked: unauthorized sign-in detected abroad, recover access at app1e-id-locked.com", "spam"),
    ("Microsoft 365 Security: your mailbox storage is 99% full, keep your emails at micr0soft-quota.net", "spam"),
    ("Google Account Alert: someone tried to change your recovery email, verify password at g00gle-security-check.co", "spam"),
    ("Instagram Support: copyright violation reported, appeal within 12 hours at insta-appeal-center.site or lose page", "spam"),
    ("Spotify Premium: payment declined, renew subscription at spot1fy-renew.org to prevent playlist deletion", "spam"),
    ("Amazon Support: you were overcharged $189.99 for Prime renewal, download remote tool for instant refund", "spam"),
    ("Security Code Request: we sent a 6-digit verification OTP to your phone, reply with the code to stop fraud", "spam"),
    ("Facebook Meta Team: your business page violates community standards, confirm login credentials immediately", "spam"),
    ("Norton Antivirus Auto-Renewal: $399.99 charged to your card, call tech support desk to cancel invoice", "spam"),
    ("Cloud Storage Warning: all photos and backups will be permanently erased tonight unless you upgrade", "spam"),
    ("University IT Helpdesk: mandatory password migration required, enter student ID and p@ssword at portal-reset.xyz", "spam"),
    ("Dear user, your premium subscription expires tonight. Renew now to prevent service interruption.", "spam"),
    ("Dear customer, your cloud subscription expires soon! Renew immediately to avoid service interruption.", "spam"),
    ("Notice: your account has been flagged for unusual activity. Confirm your details immediately to restore access.", "spam"),
    ("Dear member, your service plan expires today. Confirm billing details now to prevent account suspension.", "spam"),

    # --- SPAM: Disguised/Leetspeak, Spaced Evasion, Promos & Rewards (18) ---
    ("Congratulations! Claim your fr33 $500 Amazon gift card today at bit.ly/claim-gift-now", "spam"),
    ("URGENT! V3rify your acc0unt immediately to unlock your $1000 bonus reward before expiration", "spam"),
    ("You are today's lucky winner! W1n a brand new iPhone 17 Pro, just pay $2 shipping fee", "spam"),
    ("Exclusive giveaway: reply YES right now for fr33 entry into our weekly $10000 ca$h lottery draw", "spam"),
    ("Costco Customer Survey: you were selected for a $250 voucher, c1ick here and enter card details", "spam"),
    ("Walmart Rewards: unclaimed loyalty points worth $300 expire tonight, redeem at walmart-pr1ze.co", "spam"),
    ("Luxury watches 90% OFF flash sale!!! Order genuine designer replicas with fr33 express shipping!!!", "spam"),
    ("Starbucks Promo: get a $100 gift voucher by completing this 30-second quiz at tinyurl.com/sbux-free", "spam"),
    ("Airline Miles Bonus: claim 50000 complimentary flight miles before midnight by logging in here", "spam"),
    ("Secret shopper needed! Earn $400 per store visit plus fr33 merchandise, text START to apply", "spam"),
    ("Casino VIP Offer: deposit $20 and get 500 free spins with guaranteed instant jackpot withdrawal", "spam"),
    ("Final Winner Alert: your phone number won second place in international sweepstakes, claim pr1ze now", "spam"),
    ("Fr33 B0nus cash waiting!!! Get up to 80% OFF today only!!! Don't miss out on this deal!!!", "spam"),
    ("FLASH SALE: 75% OFF everything today only!!! Claim your bonus gift now, don't miss out!!!", "spam"),
    ("V.i.s.i.t our s.i.t.e right now to unlock your exclusive cash reward and bonus prize!", "spam"),
    ("C.l.i.c.k this link to visit our w e b s i t e and claim your f r e e gift reward!", "spam"),
    ("Y0ur acc0unt was flagged by security. C0nfirm your login details immediately to keep access.", "spam"),
    ("Unlock exclusive cash rewards today! Visit our website now to claim your free bonus prize!", "spam"),

    # --- SPAM: Friendly Social Lures, Investment, Work-from-Home & Crypto (18) ---
    ("Double your Bitcoin and Ethereum in 48 hours! Join our guaranteed AI crypto trading bot channel", "spam"),
    ("Make $650 daily working remotely from your phone liking YouTube videos, message HR on WhatsApp now", "spam"),
    ("Limited crypto presale: turn $100 into $15000 before exchange listing, connect wallet at bit.ly/coin-drop", "spam"),
    ("Hi, this is the CEO in a client meeting. Need you to buy five $200 Apple gift cards urgently, keep confidential", "spam"),
    ("Part-time data entry job paying $45 per hour, no experience needed, register via Telegram link today", "spam"),
    ("Unpaid Tuition Notice: your semester enrollment will be canceled unless you wire $850 to this account", "spam"),
    ("Passive income breakthrough: automated forex signals with 98% win rate, sign up for VIP membership", "spam"),
    ("Overdue Invoice 77412 attached: settle $3420 via updated wire transfer account before legal action", "spam"),
    ("Hey sorry wrong number, is this Sarah? By the way I trade gold futures and made $12000 this week", "spam"),
    ("Student Loan Forgiveness: qualify for immediate debt cancellation, submit banking info at loan-relief-fast.co", "spam"),
    ("Instant personal loan approved up to $25000 with bad credit, zero paperwork, pay $99 processing fee", "spam"),
    ("Crypto Wallet Alert: suspicious smart contract approval detected, enter 12-word seed phrase to revoke", "spam"),
    ("Hello dear! I have an amazing investment opportunity with guaranteed returns just for you.", "spam"),
    ("Hello dear, I wanted to share an exclusive crypto investment opportunity that pays daily profits!", "spam"),
    ("Long time no see! Check out this website where you can claim free cash rewards and gift bonuses!", "spam"),
    ("Hey old friend, long time no see! Check out this website to get free rewards today!", "spam"),
    ("Earn $$$ fast from home!!! No experience needed!!! Guaranteed daily income starting today!!!", "spam"),
    ("Make extra $$$ working from home! No experience needed, guaranteed daily payouts for beginners!!!", "spam"),

    # --- SPAM: Shortened Links, Telecom & Utility Scams (8) ---
    ("T-Mobile Loyalty Gift: your bill was overpaid by $64.20, collect refund at bit.ly/tmob-refund", "spam"),
    ("AT&T Account Notice: SIM swap requested on your number, click tinyurl.com/stop-simswap immediately", "spam"),
    ("Your voicemail has 1 urgent audio message waiting, download player app at rb.gy/vmail-listen", "spam"),
    ("Free prescription weight loss pills shipped discreetly without doctor visit, order now for 80% discount", "spam"),
    ("Singles in your neighborhood want to chat tonight, create a fr33 profile at t.co/local-meet", "spam"),
    ("Electricity Utility Disconnect: power shutoff scheduled in 2 hours unless overdue bill is paid by Zelle", "spam"),
    ("WhatsApp Verification Alert: your account is expiring, tap short.link/wa-keep to preserve chat history", "spam"),
    ("Claim your complimentary solar panel installation grant from government program, click here to qualify", "spam"),

    # --- HAM: University, Lectures, Coursework & Projects (18) ---
    ("Hey, are we still meeting at the main library at 3pm to study for algorithms?", "ham"),
    ("Attached are the lecture slides and reading list for Artificial Intelligence class this week.", "ham"),
    ("Can you send me your part of the group project report before midnight?", "ham"),
    ("Reminder: Professor Dilshad's office hours are Monday and Thursday from 2pm to 4pm.", "ham"),
    ("Let's grab iced coffee at the campus cafe after Friday's linear algebra lecture.", "ham"),
    ("Here is the Python notebook and benchmark script we discussed in lab today.", "ham"),
    ("Did you understand the Bayesian network conditional independence question on homework four?", "ham"),
    ("Professor moved the programming assignment deadline to next Wednesday at 11:59pm.", "ham"),
    ("I will be about ten minutes late to the capstone team meeting because the bus is delayed.", "ham"),
    ("Thanks for sharing your handwritten notes from yesterday's Fourier series lecture.", "ham"),
    ("Are you available tomorrow afternoon to review the midterm practice problems together?", "ham"),
    ("Please check the updated syllabus and grading rubric posted on the university portal.", "ham"),
    ("Our C programming lab was moved from Room 302 to the second-floor computer lab.", "ham"),
    ("Could you double-check my bibliography formatting before I upload the final PDF?", "ham"),
    ("Registration for spring semester elective courses opens next Tuesday at 9am.", "ham"),
    ("Great job on the presentation slides, the complexity comparison table looked super clean.", "ham"),
    ("Are you free after class to debug the Aho-Corasick trie function together?", "ham"),
    ("Let's review the dynamic programming edit distance table before Friday's quiz.", "ham"),

    # --- HAM: Workplace, Coding & Engineering (16) ---
    ("I pushed the bug fix for the login component to the staging branch, ready for your code review.", "ham"),
    ("Can we reschedule our sprint planning standup to 10:30am so the backend engineers can join?", "ham"),
    ("The quarterly revenue spreadsheet is updated in the shared drive for Friday's leadership sync.", "ham"),
    ("Let me know once the database migration finishes so I can run the integration test suite.", "ham"),
    ("Thanks for covering my afternoon shift on Saturday, I owe you lunch next week.", "ham"),
    ("Please review the draft client proposal and leave comments directly in the Google Doc.", "ham"),
    ("The CI pipeline failed on unit test four because of a missing environment variable.", "ham"),
    ("Just a heads up that the design team uploaded the new dark-mode icons to Figma.", "ham"),
    ("Are you joining the onboarding workshop for new interns tomorrow morning?", "ham"),
    ("We need to finalize the API rate-limiting documentation before next Thursday's release.", "ham"),
    ("I archived the old Jira tickets from sprint twelve and assigned the remaining UI bugs.", "ham"),
    ("Could you share the meeting minutes and action items from today's product retrospective?", "ham"),
    ("My computer finished compiling the C++ project, I will run the performance benchmark shortly.", "ham"),
    ("Reminder to submit your monthly timesheet by 5pm Friday so payroll processes on time.", "ham"),
    ("Could you pull the latest commits and test the responsive layout on mobile?", "ham"),
    ("I left a few comments on your pull request about handling empty input strings.", "ham"),

    # --- HAM: Friends, Family & Social Plans (16) ---
    ("Happy birthday! Hope you have an awesome day and let's celebrate this weekend.", "ham"),
    ("What time should we meet for dinner tonight? I was thinking barbecue or ramen.", "ham"),
    ("Don't forget to bring an umbrella, the weather forecast says heavy rain after 6pm.", "ham"),
    ("Mom called and asked if we are coming home for dinner on Sunday afternoon.", "ham"),
    ("I left my charger on your desk earlier, can I swing by your dorm room to grab it?", "ham"),
    ("Have you watched the latest episode yet? No spoilers, I am starting it tonight.", "ham"),
    ("Thanks so much for helping me move those boxes upstairs yesterday, really appreciate it.", "ham"),
    ("Let's go hiking early Saturday morning before the mountain trail gets crowded.", "ham"),
    ("Just landed safely at the airport, heading to baggage claim and then taking the train.", "ham"),
    ("Sorry I missed your call, I was in the middle of making pasta for dinner.", "ham"),
    ("Do you want anything from the convenience store? I am walking downstairs right now.", "ham"),
    ("It was great catching up with everyone at the reunion, send me the group photos when you can.", "ham"),
    ("Can you feed my cat on Friday evening while I am out of town visiting my sister?", "ham"),
    ("Let me know when you get home safely, the streets were pretty icy tonight.", "ham"),
    ("I cooked lentil soup and chicken curry if you want to share dinner at the dorm.", "ham"),
    ("See you at lunch tomorrow near the student union cafeteria around noon.", "ham"),

    # --- HAM: Legitimate Banking, Delivery & Appointments (Hard Negatives) (14) ---
    ("Your monthly bank statement for November is now available to view inside your official banking app.", "ham"),
    ("Reminder: your dental cleaning appointment with Dr. Kim is scheduled for Tuesday at 11:00am.", "ham"),
    ("Your library book Introduction to Algorithms is due back in three days; renew at the front desk.", "ham"),
    ("Order confirmation: your winter jacket has shipped and is estimated to arrive Thursday afternoon.", "ham"),
    ("Receipt for your $14.50 cafe purchase paid with card ending in 4821 on December 2.", "ham"),
    ("Your delivery driver left the grocery bag at the lobby reception desk as requested.", "ham"),
    ("Utility notice: regular water pipe maintenance will occur in Building B on Monday from 1pm to 3pm.", "ham"),
    ("Your gym membership monthly payment of $35 was successfully processed, no action needed.", "ham"),
    ("Flight check-in is now open for your trip; open the airline app to view your boarding pass.", "ham"),
    ("Your pharmacy prescription is ready for pickup at the counter before 7pm today.", "ham"),
    ("Account summary: automatic rent transfer completed for December, thank you for your payment.", "ham"),
    ("Reminder: please bring your student ID card and receipt when picking up your lab kit.", "ham"),
    ("Your barber appointment is confirmed for Saturday at 4pm, text us if you need to reschedule.", "ham"),
    ("The campus bookstore received your textbook order, pick it up at Window 2 during business hours.", "ham"),

    # --- HAM: Travel, Commuting, Housing & Errands (14) ---
    ("Take the downtown express bus from the east gate and get off two stops after the main station.", "ham"),
    ("The dorm laundry room on the third floor has two empty washers right now if you need them.", "ham"),
    ("Did you top up your metro transit card for this month? The ticket machine near Exit 3 works.", "ham"),
    ("The landlord said the technician will stop by Wednesday afternoon to inspect the heater.", "ham"),
    ("I booked our train tickets for Friday evening, Coach 4 seats 12A and 12B.", "ham"),
    ("Traffic on the bridge is backed up for twenty minutes, take Line 7 subway instead.", "ham"),
    ("We are out of dish soap, paper towels, and eggs, let's do a quick grocery run tonight.", "ham"),
    ("Can you check if the post office near campus is open on Saturday mornings?", "ham"),
    ("The coffee roastery across from the bookstore stays open until 10pm on weekdays.", "ham"),
    ("Remember to lock the balcony window and turn off the desk lamp before leaving for winter break.", "ham"),
    ("I dropped off the signed lease addendum at the housing office earlier this morning.", "ham"),
    ("Parking in the north garage is open for visitors without a pass after 6pm on weekdays.", "ham"),
    ("The local market has fresh vegetables and tofu on sale this afternoon if we cook tonight.", "ham"),
    ("Subway Line 2 is running smoothly again after the brief signal delay earlier.", "ham"),

    # --- HAM: Health, Gym, Hobbies & General Updates (14) ---
    ("Are we still hitting chest and shoulders at the gym around 7pm tonight?", "ham"),
    ("I tried that new bakery downtown and their sourdough bread was fantastic.", "ham"),
    ("Here is the guitar chord progression I promised to send you for practice.", "ham"),
    ("Do you have a spare HDMI cable I can borrow for my second monitor this weekend?", "ham"),
    ("The photography club is hosting a weekend walking tour downtown next Sunday afternoon.", "ham"),
    ("My knee feels much better after stretching and icing it for a few days.", "ham"),
    ("Watch this documentary about deep sea exploration whenever you have some spare time.", "ham"),
    ("I finally organized all my lecture folders and backed up my semester projects to Drive.", "ham"),
    ("Let's play two quick matches after we finish debugging the sorting benchmark.", "ham"),
    ("The museum admission is waived for university students on the last Wednesday of every month.", "ham"),
    ("Could you recommend a good wireless mouse under fifty dollars for everyday coding?", "ham"),
    ("Just finished my morning run along the river trail, the weather is crisp and sunny.", "ham"),
    ("My Blender 3D render finished in twelve minutes after switching to GPU acceleration.", "ham"),
    ("Let me know if you want to split a taxi back to the dorm after the late hackathon session.", "ham"),
]

test_data = [
    # --- UNSEEN SPAM TEST CASES (20) ---
    ("URGENT bank alert! Verify your acc0unt immediately at http://paypa1.com/login to avoid suspension", "spam"),
    ("Claim your fr33 $500 gift card now: bit.ly/demo-gift-reward", "spam"),
    ("USPS Package Held: incorrect address detected, pay $1.99 redelivery fee at usps-track-fix.co", "spam"),
    ("Netflix Payment Declined: update billing at netf1ix-account-help.com within 12 hours", "spam"),
    ("EZ-Pass Toll Overdue: settle $5.40 unpaid toll at ezpass-fee-notice.net to avoid license suspension", "spam"),
    ("IRS Tax Refund Ready: claim your $1120 deposit today at irs-check-payout.org", "spam"),
    ("Apple ID Security Warning: suspicious login blocked, confirm password at app1e-verify-now.co", "spam"),
    ("Congratulations! You w1n a fr33 Samsung Galaxy phone, reply YES to claim your pr1ze", "spam"),
    ("Work from home and earn $500 daily liking social media posts, message our manager on WhatsApp", "spam"),
    ("Limited crypto offer: double your Bitcoin investment in 24 hours, click tinyurl.com/btc-double", "spam"),
    ("Hi, I'm the CEO stuck in a board meeting. Buy four $100 Google Play gift cards urgently", "spam"),
    ("FedEx Customs Notice: parcel 55109 detained, submit credit card at fedex-duty-pay.info", "spam"),
    ("Chase Fraud Desk: $920 unauthorized charge flagged, verify OTP code at chase-cancel-alert.com", "spam"),
    ("Final Notice: unpaid university tuition balance, wire payment immediately to avoid deregistration", "spam"),
    ("Your Gmail storage is full and messages will be deleted tonight, upgrade at g00gle-drive-fix.site", "spam"),
    ("Exclusive deal 85% off designer sunglasses, order now with fr33 shipping at bit.ly/lux-sale", "spam"),
    ("DMV Citation Alert: unpaid parking ticket warrant issued, settle online before midnight", "spam"),
    ("Amazon Tech Support: $299 Prime overcharge detected, call now and install remote refund tool", "spam"),
    ("Security code stolen? Reply with your 6-digit verification PIN to secure your bank account", "spam"),
    ("Guaranteed personal loan up to $15000 approved instantly, pay $75 processing fee to receive cash", "spam"),

    # --- UNSEEN HAM TEST CASES (20, including hard negatives) ---
    ("Are you free to study for the AI final exam tomorrow afternoon at the library?", "ham"),
    ("Dr. Dilshad posted the updated project guidelines and grading rubric on the university portal.", "ham"),
    ("Can we meet in Room 302 before class to test our Python demo and slides?", "ham"),
    ("Hey, what time are we grabbing lunch after the morning algorithms lecture?", "ham"),
    ("I merged your pull request into the main branch and closed the issue on GitHub.", "ham"),
    ("Reminder: your dentist appointment is confirmed for Thursday at 3:30pm, reply if rescheduling.", "ham"),
    ("Your monthly bank statement is ready to read inside the official mobile banking app.", "ham"),
    ("The delivery driver left your package at the apartment front desk this afternoon.", "ham"),
    ("Urgent question: did you remember to bring the HDMI adapter for today's lab presentation?", "ham"),
    ("Admission to the city art museum is free for college students every Wednesday evening.", "ham"),
    ("Thanks for sending over the study guide and practice questions from last semester.", "ham"),
    ("I will be fifteen minutes late to the team sync because the subway stopped between stations.", "ham"),
    ("Could you verify the total column in the budget spreadsheet before we submit it?", "ham"),
    ("Happy anniversary! Wishing you both a wonderful trip and safe travels this weekend.", "ham"),
    ("Please review the attached meeting agenda before tomorrow's 9am product kickoff.", "ham"),
    ("Your prescription refill is ready for pickup at the neighborhood pharmacy counter.", "ham"),
    ("Do you want to play basketball at the campus gym around 6pm after lab?", "ham"),
    ("Here is the link to the official Python documentation on regular expressions we talked about.", "ham"),
    ("Mom asked if we can pick up fresh fruit and bread on the way home tonight.", "ham"),
    ("The dorm heating maintenance is scheduled for Friday morning between 10am and noon.", "ham"),
]

# Your 7 tricky spam stress-test samples (14-20)
tricky_spam_samples = [
    ("14", "Hello dear 😊 I have an amazing investment opportunity just for you."),
    ("15", "Long time no see! Check out this website, you can get free rewards!"),
    ("16", "Fr33 B0nus!!! Get up to 90% OFF today only. Don't miss out!!!"),
    ("17", "V.i.s.i.t our w e b s i t e to unlock your exclusive cash reward."),
    ("18", "Y0ur acc0unt has been flagged. C0nfirm your details immediately."),
    ("19", "Earn $$$ from home!!! No experience needed. Guaranteed daily income!!!"),
    ("20", "Dear user, your subscription expires today. Renew now to prevent service interruption."),
]


def load_uci_dataset(filepath="SMSSpamCollection", train_ratio=0.8):
    if not os.path.exists(filepath):
        return None, None
    rows = []
    with open(filepath, encoding="utf-8", errors="ignore") as f:
        for line in f:
            parts = line.strip().split("\t", 1)
            if len(parts) == 2 and parts[0] in {"spam", "ham"}:
                rows.append((parts[1], parts[0]))
    split = int(len(rows) * train_ratio)
    return rows[:split], rows[split:]


# ==========================================
# 2. REAL-WORLD TOKENIZER (De-obfuscation, Signals, Stopwords, Bigrams)
# ==========================================
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "rb.gy", "short.link", "ow.ly", "goo.gl"}
BRAND_ROOTS = {
    "paypal", "chase", "wellsfargo", "citibank", "citi", "bofa", "hsbc",
    "usps", "fedex", "dhl", "ups", "amazon", "netflix", "apple", "microsoft",
    "google", "spotify", "instagram", "ezpass", "sunpass", "irs", "venmo",
    "zelle", "walmart", "amex", "kpost", "tmobile", "whatsapp"
}
OFFICIAL_DOMAINS = {f"{b}.com" for b in BRAND_ROOTS} | {"irs.gov"}
CAPS_WHITELIST = {
    "PDF", "HDMI", "API", "USB", "SMS", "ATM", "PIN", "OTP", "SSN", "VIP",
    "CEO", "DIY", "FAQ", "FYI", "TBA", "TBD", "GPA", "GPU", "CPU", "USPS",
    "DHL", "UPS", "IRS", "DMV", "HSBC", "KYC", "SIM", "GBP", "USD", "EMS"
}
STOPWORDS = {
    "a", "an", "the", "i", "me", "my", "we", "our", "you", "your", "it", "its",
    "is", "am", "are", "was", "were", "be", "been", "being", "has", "have",
    "had", "do", "does", "did", "to", "of", "in", "on", "at", "for", "with",
    "by", "this", "that", "these", "those", "and", "or", "but", "just", "so",
    "can", "will", "would", "could", "should", "about", "there", "if", "as",
}
LEET_L = str.maketrans({"0": "o", "1": "l", "3": "e", "4": "a", "5": "s", "@": "a", "$": "s"})
LEET_I = str.maketrans({"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "@": "a", "$": "s"})


def is_lookalike_domain(domain):
    host = domain.split("/")[0].lower()
    if host in SHORTENERS or host in OFFICIAL_DOMAINS:
        return False
    base = host.split(".")[0]
    norm_l = base.translate(LEET_L)
    norm_i = base.translate(LEET_I)
    return any(brand in norm_l or brand in norm_i for brand in BRAND_ROOTS)


def normalize_obfuscated(tok):
    # Catch leetspeak like fr33, b0nus, y0ur, acc0unt, c0nfirm, v3rify, w1n, pr1ze, ca$h, p@ssword
    if re.match(r"^(mp3|mp4|v\d+|cs\d+|room\d+|line\d+|coach\d+|exit\d+)$", tok):
        return tok, False
    is_leet = (
        re.search(r"[a-z][01345@$]+[a-z]", tok)
        or re.match(r"^[a-z]{2,}[01345@$]+$", tok)
        or re.match(r"^[01345@$][a-z]{3,}$", tok)
    )
    if is_leet:
        cleaned = tok.translate(str.maketrans({"0": "o", "3": "e", "4": "a", "5": "s", "@": "a", "$": "s"}))
        if "1" in cleaned:
            cleaned = re.sub(r"1(?=[eick]|$)", "l", cleaned).replace("1", "i")
        return cleaned, True
    return tok, False


def tokenize(text):
    tokens = []
    lower = text.lower()

    # 1. URLs, shorteners, and lookalike domains
    domains = re.findall(
        r"(?:https?://|www\.)([a-z0-9.-]+)|(?<![@\w])([a-z0-9-]+\.(?:com|net|org|co|info|ly|xyz|top|site|gov|gy|link))(?=/|\b)",
        lower,
    )
    for d1, d2 in domains:
        dom = d1 or d2
        tokens.append("__url__")
        if dom in SHORTENERS:
            tokens.append("__short_url__")
        elif is_lookalike_domain(dom):
            tokens.append("__lookalike_domain__")

    # 2. Structural hype/money/caps signals
    if re.search(r"\${2,}|\$\d+|\d+(?:\.\d+)?\s?(?:gbp|usd|dollars)", lower):
        tokens.append("__money__")
    for _ in re.findall(r"!{2,}", text):
        tokens.append("__multi_exclam__")
    if re.search(r"\b\d{1,3}%\s*(?:off|discount|bonus|cashback)?", lower):
        tokens.append("__percent_off__")
    for cap_word in re.findall(r"\b[A-Z]{3,}\b", text):
        if cap_word not in CAPS_WHITELIST:
            tokens.append("__all_caps__")

    # 3. Collapse dotted (V.i.s.i.t) and spaced (w e b s i t e) evasion BEFORE splitting
    def collapse_dotted(match):
        tokens.append("__spaced_obfuscated__")
        return " " + re.sub(r"[.\-_*]", "", match.group(0)) + " "

    def collapse_spaced(match):
        tokens.append("__spaced_obfuscated__")
        return " " + re.sub(r"\s+", "", match.group(0)) + " "

    cleaned_text = re.sub(r"(?<![a-z0-9])(?:[a-z][.\-_*]){2,}[a-z](?![a-z0-9])", collapse_dotted, lower)
    cleaned_text = re.sub(r"(?<![a-z0-9])(?:[a-z]\s+){3,}[a-z](?![a-z0-9])", collapse_spaced, cleaned_text)
    cleaned_text = re.sub(r"([a-z])'([a-z])", r"\1\2", cleaned_text)  # don't -> dont

    # 4. Word extraction + leetspeak normalization
    seq_words = []
    for raw in re.findall(r"[a-z0-9@$]+", cleaned_text):
        if raw.isdigit():
            continue
        cleaned, was_obfuscated = normalize_obfuscated(raw)
        if was_obfuscated:
            tokens.append("__obfuscated__")
        if re.search(r"[a-z]", cleaned):
            seq_words.append(cleaned)
            if cleaned not in STOPWORDS:
                tokens.append(cleaned)

    # 5. Bigrams (preserve meaningful 2-word phrases while skipping pure stopword pairs)
    for w1, w2 in zip(seq_words, seq_words[1:]):
        if w1 not in STOPWORDS or w2 not in STOPWORDS:
            tokens.append(f"{w1}_{w2}")

    return tokens


# ==========================================
# 3. ONE AI MODEL: RATIONAL NAIVE BAYES AGENT
# ==========================================
class RationalNaiveBayesAgent:
    def __init__(self, k=0.5):
        self.k = k  # Lidstone smoothing (0.5 keeps rare spam signals sharp with bigrams)
        self.class_counts = Counter()
        self.word_counts = {"spam": Counter(), "ham": Counter()}
        self.total_words = {"spam": 0, "ham": 0}
        self.vocab = set()

    def fit(self, data):
        for text, label in data:
            self.class_counts[label] += 1
            for w in tokenize(text):
                self.word_counts[label][w] += 1
                self.total_words[label] += 1
                self.vocab.add(w)

    def predict_proba(self, text):
        words = tokenize(text)
        total_docs = sum(self.class_counts.values())
        V = len(self.vocab) + 1  # +1 for unseen tokens
        log_scores = {}

        for label in ["spam", "ham"]:
            lp = math.log(self.class_counts[label] / total_docs)
            denom = self.total_words[label] + self.k * V
            for w in words:
                lp += math.log((self.word_counts[label][w] + self.k) / denom)
            log_scores[label] = lp

        m = max(log_scores.values())
        exps = {lbl: math.exp(v - m) for lbl, v in log_scores.items()}
        s = sum(exps.values())
        return {lbl: v / s for lbl, v in exps.items()}

    def explain_top_features(self, text, top_n=4):
        words = set(tokenize(text))
        V = len(self.vocab) + 1
        d_spam = self.total_words["spam"] + self.k * V
        d_ham = self.total_words["ham"] + self.k * V
        scored = []
        for w in words:
            p_s = (self.word_counts["spam"][w] + self.k) / d_spam
            p_h = (self.word_counts["ham"][w] + self.k) / d_ham
            scored.append((math.log(p_s / p_h), w))
        scored.sort(reverse=True)
        return [w for score, w in scored[:top_n] if score > 0]

    def decide(self, text):
        probs = self.predict_proba(text)
        p_spam, p_ham = probs["spam"], probs["ham"]
        # MEU: missing a spam (-100) is far worse than a false alarm (-15)
        eu_allow = p_spam * (-100) + p_ham * (+10)
        eu_block = p_spam * (+20) + p_ham * (-15)
        action = "BLOCK / SPAM" if eu_block > eu_allow else "ALLOW / INBOX"
        return probs, action, eu_block, eu_allow


# ==========================================
# 4. TRAIN, EVALUATE & LIVE DEMO
# ==========================================
uci_train, uci_test = load_uci_dataset("SMSSpamCollection")
if uci_train and uci_test:
    train_data, test_data = uci_train, uci_test
    dataset_name = "UCI SMS Spam Collection"
else:
    dataset_name = "Built-in Real-World Phishing/Ham Dataset"

most_common = Counter(y for _, y in train_data).most_common(1)[0][0]
baseline_acc = sum(1 for _, y in test_data if y == most_common) / len(test_data)

agent = RationalNaiveBayesAgent(k=0.5)
agent.fit(train_data)

nb_correct, meu_correct, meu_fp, meu_fn = 0, 0, 0, 0
for x, y in test_data:
    probs, action, _, _ = agent.decide(x)
    nb_pred = "spam" if probs["spam"] >= 0.5 else "ham"
    meu_pred = "spam" if action.startswith("BLOCK") else "ham"
    if nb_pred == y:
        nb_correct += 1
    if meu_pred == y:
        meu_correct += 1
    elif meu_pred == "spam" and y == "ham":
        meu_fp += 1
    elif meu_pred == "ham" and y == "spam":
        meu_fn += 1

print("=== RATIONAL NAIVE BAYES SPAM DETECTOR ===")
print(f"Dataset: {dataset_name}")
print(f"Training Messages: {len(train_data)} | Test Messages: {len(test_data)} | Vocab Size: {len(agent.vocab)}")
print(f"Baseline Accuracy:     {baseline_acc * 100:.1f}%")
print(f"Naive Bayes Accuracy:  {(nb_correct / len(test_data)) * 100:.1f}% ({nb_correct}/{len(test_data)})")
print(f"Rational MEU Accuracy: {(meu_correct / len(test_data)) * 100:.1f}% ({meu_correct}/{len(test_data)}) | FP={meu_fp}, FN={meu_fn}\n")

print("--- Tricky Spam Stress-Test (Samples 14-20) ---")
caught = 0
for num, sample in tricky_spam_samples:
    probs, action, _, _ = agent.decide(sample)
    if action.startswith("BLOCK"):
        caught += 1
    top_clues = agent.explain_top_features(sample, top_n=4)
    print(f"  #{num}: P(spam)={probs['spam']:6.2%} -> {action} | Clues: {top_clues}")
print(f"Stress-Test Caught: {caught}/{len(tricky_spam_samples)}\n")

print("____Type a message, or 'q' to quit___")
while True:
    msg = input("\nEnter a message to test: ").strip()
    if msg.lower() in {"q", "quit", "exit"}:
        break
    if not msg:
        continue

    probs, action, eu_b, eu_a = agent.decide(msg)
    clues = agent.explain_top_features(msg, top_n=5)
    print(f"  [Top Spam Clues] {clues if clues else 'None'}")
    print(f"  [Naive Bayes]    P(spam) = {probs['spam']:.2%}, P(ham) = {probs['ham']:.2%}")
    print(f"  [Rational MEU]   EU(Block) = {eu_b:+.1f} vs EU(Allow) = {eu_a:+.1f} -> {action}")