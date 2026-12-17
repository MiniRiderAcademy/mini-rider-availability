"""Builds availability.json for the Mini Rider Academy website widgets.
Edit the SNAPSHOT section with what Sawyer shows, then run: python3 build_data.py"""
import json, datetime
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))
SET = "https://www.hisawyer.com/mini-rider-academy/schedules/activity-set/"
TR = "Timber Run · 866 O'Kelly Chapel Rd"
MLF = "My Little Farmer Durham · 8794 NC-751"

# ===== SNAPSHOT (from Sawyer) =====
# Private lessons: open dates per Sawyer appointment listing (its id is the end of the booking link)
INSTRUCTORS = {
  "4798accd-5e91-47c9-af54-1035dd91f55f": ["2026-12-17","2026-12-29","2026-12-30","2027-01-03","2027-01-06","2027-01-07","2027-01-10"],  # Sarah lead-line
  "20751365-5bca-4f87-97a9-a365c0b04052": ["2026-12-17","2026-12-18","2027-01-06","2027-01-08","2027-01-10","2027-01-20","2027-01-21","2027-01-24","2027-01-28","2027-02-07","2027-02-10","2027-02-11","2027-02-17","2027-02-21","2027-02-24"],  # Sheltyn lead-line
  "33d1b184-afa5-4ae1-a6ad-fa0c1d40e9f4": ["2027-01-07","2027-01-14","2027-01-21","2027-01-28","2027-02-04","2027-02-11","2027-02-18","2027-02-25"],  # Makayla lead-line (weekly only: no Single button; dates come from the recurring_available_dates request when the page loads)
  "bde2bc02-7669-458c-a448-37d834715fe5": [],  # Lindsey lead-line
  "adc24ddf-a692-424a-9019-c02fd0218093": ["2026-12-18","2026-12-21","2026-12-23","2026-12-30","2027-01-02","2027-01-06","2027-01-07","2027-01-20","2027-01-21","2027-01-22","2027-01-23","2027-01-27","2027-01-28","2027-01-29","2027-01-30","2027-02-03","2027-02-04","2027-02-05","2027-02-06","2027-02-10","2027-02-11","2027-02-12","2027-02-13","2027-02-17","2027-02-18","2027-02-19","2027-02-20","2027-02-24","2027-02-26","2027-02-27"],  # Lindsey Equestrian Club
  "0c1aba9d-c5a4-408b-bb9b-48ed215088d5": [],  # Anna
  "93a95b19-4fa9-4c38-955d-09fa7e836f19": ["2026-12-17"],  # Alternate Instructor
  "cafefbd3-7483-4bb4-9540-a474ed3af7d2": ["2027-01-07","2027-01-15","2027-01-21","2027-01-28","2027-01-29","2027-02-18","2027-02-19","2027-02-25","2027-02-26"],  # Sheltyn Equestrian Club
  "1094a39a-66c1-4c28-9ee5-3df8fea66186": ["2027-01-02","2027-01-09","2027-01-23","2027-01-30","2027-02-13","2027-02-20","2027-02-27"],  # Anastasia (Ana) Equestrian Club
}
# Classes & events. program: "groups" | "events_open" (open to everyone) | "events_members"
# sessions: {date: "open" | spots-left number | "full"}
def g(time, ampm, title, ages, price, sessions, set_id, length="60 min", where=TR, **kw):
    return dict(program="groups", time=time, ampm=ampm, length=length, title=title, ages=ages, where=where, price=price, sessions=sessions, link=SET+set_id, **kw)
def ev(program, time, ampm, length, title, ages, where, price, sessions, set_id):
    d = dict(program=program, time=time, ampm=ampm, length=length, title=title, ages=ages, where=where, price=price, sessions=sessions, link=SET+set_id)
    d.update(tag="Open to everyone", open=True) if program=="events_open" else d.update(tag="Members only")
    return d
RR, AC, PF = "Rising Riders Group", "Academy Group", "Performance Group"
CLASSES = [
  g("10:00","am",RR,"Ages 6–12","$65",{"2026-12-20":2},"2123482"),
  g("11:30","am",RR,"Ages 6–12","$65",{"2026-12-20":"full"},"2123485"),
  g("10:00","am",RR,"Ages 6–12","$65",{"2026-12-28":"full"},"2145484"),
  g("10:00","am",RR,"Ages 6–12","$65",{"2026-12-29":2},"2145490"),
  g("10:00","am",RR,"Ages 6–12","$65",{"2026-12-30":2},"2145499"),
  g("10:00","am",RR,"Ages 6–12","$65",{"2026-12-31":2},"2145542"),
  g("10:00","am",RR,"Ages 6–12","$60",{"2027-01-03":"open","2027-01-24":"open","2027-01-31":"open","2027-02-07":"open","2027-02-14":"open","2027-02-21":"open","2027-02-28":"open"},"2145567"),
  g("11:30","am",RR,"Ages 6–12","$60",{"2027-01-03":"open","2027-01-24":"open","2027-01-31":"open","2027-02-07":"open","2027-02-14":"open","2027-02-21":"open","2027-02-28":"open"},"2145570"),
  g("4:00","pm",PF,"Ages 6–18","$60",{"2026-12-22":"full","2026-12-29":"full"},"2111764"),
  g("11:30","am",PF,"Ages 6–18","$65",{"2026-12-29":2},"2145516"),
  g("4:00","pm",PF,"Ages 6–18","$65",{"2027-01-05":1,"2027-01-19":1,"2027-01-26":1,"2027-02-02":1,"2027-02-09":1,"2027-02-16":1,"2027-02-23":1},"2145599"),
  g("3:00","pm",AC,"Ages 6–18","$60",{"2026-12-17":2},"2119856"),
  g("4:10","pm",AC,"Ages 6–18","$60",{"2026-12-17":"full"},"2111775"),
  g("11:00","am",AC,"Ages 6–18","$65",{"2026-12-18":2},"2145478"),
  g("1:30","pm",AC,"Ages 6–18","$75",{"2026-12-18":"full"},"2111817",length="90 min"),
  g("10:10","am",AC,"Ages 6–18","$60",{"2026-12-19":"full","2027-01-02":"full"},"2111828"),
  g("10:10","am",AC,"Ages 6–18","$60",{"2026-12-19":"open"},"2145547"),
  g("11:30","am",AC,"Ages 6–18","$60",{"2026-12-19":"full"},"1973816"),
  g("1:00","pm",AC,"Ages 6–18","$65",{"2026-12-19":"full","2027-01-02":1},"2111826"),
  g("12:30","pm",AC,"Ages 6–18","$65",{"2026-12-21":2},"2145481"),
  g("11:30","am",AC,"Ages 6–18","$65",{"2026-12-28":"full"},"2145512"),
  g("11:30","am",AC,"Ages 6–18","$65",{"2026-12-30":2},"2145526"),
  g("11:30","am",AC,"Ages 6–18","$65",{"2026-12-31":2},"2145538"),
  g("10:10","am",AC,"Ages 6–18","$65",{"2027-01-23":2,"2027-01-30":2,"2027-02-06":2,"2027-02-13":2,"2027-02-20":2,"2027-02-27":2},"2145561"),
  g("11:30","am",AC,"Ages 6–18","$65",{"2027-01-02":2,"2027-01-23":2,"2027-01-30":2,"2027-02-06":2,"2027-02-13":2,"2027-02-20":2,"2027-02-27":2},"2145565"),
  ev("events_open","10:00","am","90 min","Reindeer Rides","Ages 3–10",MLF,"$40",{"2026-12-20":"open"},"2096786"),
  ev("events_open","1:00","pm","2 hours","Reindeer Rides","Ages 3–10",MLF,"$40",{"2026-12-20":"open"},"2096787"),
  ev("events_open","11:00","am","11 am – 2 pm","Minis & Marshmallows","Ages 3–10",MLF,"$35",{"2026-12-29":"open"},"2096810"),
  ev("events_open","11:00","am","11 am – 2 pm","Minis & Marshmallows","Ages 3–10",MLF,"$35",{"2026-12-30":"open"},"2096809"),
]
# ==================================
out = {
  "updated": NOW.isoformat(timespec="minutes"),
  "updated_label": NOW.strftime("%B %-d, %Y at %-I:%M %p").replace("AM","am").replace("PM","pm"),
  "instructors": INSTRUCTORS,
  "classes": CLASSES,
}
json.dump(out, open("availability.json","w"), ensure_ascii=False, indent=1)
print("wrote availability.json:", len(CLASSES), "classes,", sum(len(v) for v in INSTRUCTORS.values()), "private dates")
