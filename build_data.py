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
  "4798accd-5e91-47c9-af54-1035dd91f55f": ["2026-12-02","2026-12-03","2026-12-06","2026-12-09","2026-12-10","2026-12-16","2026-12-17","2026-12-29","2026-12-30","2027-01-03","2027-01-06","2027-01-07","2027-01-10"],  # Sarah lead-line
  "20751365-5bca-4f87-97a9-a365c0b04052": ["2026-12-02","2026-12-03","2026-12-06","2026-12-09","2026-12-10","2026-12-16","2026-12-17","2027-01-06","2027-01-07","2027-01-10"],  # Sheltyn lead-line
  "bde2bc02-7669-458c-a448-37d834715fe5": [],  # Lindsey lead-line
  "adc24ddf-a692-424a-9019-c02fd0218093": ["2026-12-09","2026-12-16"],  # Lindsey Equestrian Club
  "0c1aba9d-c5a4-408b-bb9b-48ed215088d5": ["2026-12-02","2026-12-09"],  # Anna
  "93a95b19-4fa9-4c38-955d-09fa7e836f19": ["2026-12-03","2026-12-10","2026-12-12","2026-12-17","2026-12-19"],  # Alternate Instructor
  "cafefbd3-7483-4bb4-9540-a474ed3af7d2": ["2026-12-04","2026-12-17","2026-12-18","2027-01-07","2027-01-08"],  # Sheltyn Equestrian Club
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
  g("10:00","am",RR,"Ages 6–12","$60",{"2026-12-06":"full","2026-12-13":"full"},"2111824"),
  g("11:30","am",RR,"Ages 6–12","$60",{"2026-12-06":1,"2026-12-13":"full"},"2111825"),
  g("10:00","am",RR,"Ages 6–12","$65",{"2026-12-20":2},"2123482",where=MLF),
  g("11:30","am",RR,"Ages 6–12","$65",{"2026-12-20":1},"2123485",where=MLF),
  g("3:00","pm","Group / Split Riding Lesson","Ages 6–18","$60",{"2026-12-01":1},"2083265"),
  g("4:00","pm",PF,"Ages 6–18","$60",{"2026-12-01":"full"},"1984830"),
  g("4:00","pm",PF,"Ages 6–18","$60",{"2026-12-08":"full","2026-12-15":"full","2026-12-22":"full","2026-12-29":1},"2111764"),
  g("2:00","pm","Group / Split Riding Lesson","Ages 6–18","$60",{"2026-12-03":2},"2031744"),
  g("4:30","pm",RR,"Ages 6–12","$60",{"2026-12-03":"full"},"1982650"),
  g("3:00","pm",AC,"Ages 6–18","$60",{"2026-12-10":1,"2026-12-17":1},"2119856"),
  g("4:10","pm",AC,"Ages 6–18","$60",{"2026-12-10":"full","2026-12-17":"full"},"2111775"),
  g("6:00","pm",RR,"Ages 6–12","$60",{"2026-12-04":"full"},"1972109"),
  g("3:00","pm",RR,"Ages 6–12","$60",{"2026-12-11":"full"},"1972109"),
  g("4:00","pm",AC,"Ages 6–18","$75",{"2026-12-11":1},"2111817",length="90 min"),
  g("1:30","pm",AC,"Ages 6–18","$75",{"2026-12-18":"full"},"2111817",length="90 min"),
  g("10:10","am",AC,"Ages 6–18","$60",{"2026-12-12":"full","2026-12-19":"full","2027-01-02":"open"},"2111828"),
  g("11:30","am",AC,"Ages 6–18","$60",{"2026-12-05":"full","2026-12-12":"full","2026-12-19":"full"},"1973816"),
  g("1:00","pm",AC,"Ages 6–18","$65",{"2026-12-05":1,"2026-12-12":1,"2026-12-19":2,"2027-01-02":"full"},"2111826"),
  ev("events_members","3:00","pm","60 min","Santa at the Stables","All ages",TR,"$35",{"2026-12-05":"open"},"2096802"),
  ev("events_members","11:00","am","11 am – 1:30 pm","Holiday Horse & Family Photoshoots","All ages",TR,"$65",{"2026-12-06":"open"},"2096803"),
  ev("events_open","10:00","am","90 min","Reindeer Rides","Ages 3–10",MLF,"$40",{"2026-12-13":"open","2026-12-20":"open"},"2096786"),
  ev("events_open","1:00","pm","2 hours","Reindeer Rides","Ages 3–10",MLF,"$40",{"2026-12-13":"open","2026-12-20":"open"},"2096787"),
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
