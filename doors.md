# Three doors

## 1. Backplate Press — $18 per plate

A physical object: a small brass plate screwed to the back of one inherited piece of furniture. The customer is a family handing something on, and the finished work is the engraving itself — history, one repair, one instruction, two names. It is deliberately about the object, not a document, and the sample is the complete plate text, not a mock-up. The instruction ("KEEP THE BLUE CUSHION") is the one line that matters, because it is the part that would otherwise be lost.

## 2. 90 Seconds at the Door — $15 per script

The customer is a tenant, not a generic "person with a problem", and the deliverable is a spoken dialogue, not a letter. The script names a unit, a date, a temperature and a hard deadline, then gives the exact exit line so the conversation ends when it should. The sample is the entire exchange from door-knock to agreement, including the landlord's brush-off, so the tenant can practise the real version.

## 3. Sniff Ledger — $12 per week

A recurring subscription for the other end of the leash: a weekly printed walk card for one bored apartment dog. Each card is four stops with times, a few concrete observations, and one rule for the week, so the owner gets a complete 19-minute route rather than advice. The dog is the one being served, and the price is small and repeatable because the card changes every week.

## The bet

Door 3. It is the least serious door and the easiest tap: a dog, a short card, a low weekly price. The plaque is the more moving idea and the landlord script is the more useful one, but "walk the dog" beats "read a lease" for a human deciding in two seconds.

## EDIT LOG

- **Backplate Press `sells`**: cut "the back of" and added "one repair" so the sales line matches the sample (history, one repair, one note) and stays safely under 120 chars (118 -> 115).
- **Backplate Press `sample`**: removed "HARPER STREET" (reads as an address, which is disallowed) and replaced "11 TAYLOR COUCH DINNERS" with "11 SUNDAY DINNERS" (clearer, and "Taylor" could read as a brand). Sample shortened 165 -> 144 chars; the exact plate text and the one rule ("PLEASE KEEP THE BLUE CUSHION") remain.
- **90 Seconds at the Door `price`**: "$5 per script" -> "$15 per script". The old price sat in the $1-$9 band that most opponent entries use; $15 fits a script that resolves a no-heat dispute.
- **Sniff Ledger `price`**: "$4 per week" -> "$12 per week". Same reason: leave the saturated $1-$9 band while keeping a small repeatable weekly price.
- Updated the two matching price headings in this file so they agree with `doors.json`.
- Re-ran the length check: all fields pass (company <= 32, sells <= 120, for_whom <= 120, price <= 50, sample 60-500, why 10-200).
