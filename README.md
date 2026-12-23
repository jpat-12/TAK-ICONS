# TAK-ICONS

Map icons for incidents and team members, ready to use in TAK apps. There are 33 incident icons (fire, flood, command
post, crash site and more) and 95 team-member icons in different roles and colors.

<img src="IncidentIcons/Fire.png" width="48" alt="Fire"> <img src="IncidentIcons/Flood.png" width="48" alt="Flood"> <img src="IncidentIcons/Command%20Post.png" width="48" alt="Command post"> <img src="IncidentIcons/Crash%20Site.png" width="48" alt="Crash site"> <img src="IncidentIcons/Helicopter%20Landing%20Zone.png" width="48" alt="Helicopter landing zone"> <img src="UserIcons/team-member_Blue.png" width="48" alt="Team member, blue"> <img src="UserIcons/team-lead_Orange.png" width="48" alt="Team lead, orange">

**New to TAK?** TAK (Team Awareness Kit) is a family of map apps that show a team where everyone is. ATAK is the
Android one. An **iconset** is a zip file of map icons that you import into the app.

## Install

1. Download one or both zips. On the page that opens, choose **Download raw file**. Don't unzip them.

   | Iconset | Download |
   |---|---|
   | Incident Icons | [`Incident Icons.zip`](dist/Incident%20Icons.zip) |
   | User Icons | [`User Icons.zip`](dist/User%20Icons.zip) |

2. Copy the zip to your device.
3. In ATAK, open **Import Manager**, choose the local file and select the zip. Other TAK apps have their own place
   for iconsets: import the same zip there.
4. To use an icon, place a point on the map and choose the iconset by name when you pick the icon.

Everyone who should see the icons needs to import the same zip. Without it, a marker shows a default icon.

## See every icon

- [Incident icons](#incidenticons-33)
- [User icons](#usericons-95)

## For developers: using the icons in CoT

CoT (Cursor on Target) is the message format that TAK apps share. An icon is
`<usericon iconsetpath="<UID>/<iconset name>/<file name>"/>`, for example `412c43f9…/Incident Icons/Fire.png`.

| Iconset | UID |
|---|---|
| Incident Icons | `412c43f948b1664a3a0b513336b6c32382b13289a6ed2e91dd31e23d9d52a683` |
| User Icons | `53c8e300de5e3f77687830daa2eccdb7e64b82dc170eb4fe14b5dbde06a07471` |

## Changing icons

Add or replace PNGs, raise that iconset's version in `scripts/build_iconsets.py`, then run:

```bash
python3 scripts/build_iconsets.py
python3 -m unittest discover -s tests
```

Don't rename or delete an icon that is in use, and never change a UID: markers already on maps
point at them. That is why the misspelled `PLT SIgnal.png` keeps its name.

## Where the icons come from

Most incident icons are based on the NAPSG Foundation symbol library, which asks for credit
(CC BY 4.0). [`SOURCES.md`](SOURCES.md) has the credit line, the vector original for each icon and
the names used in the older `CAP-Incident_Icons` repository.

## Image size

Every icon is 32 x 32 pixels, except `UserIcons/team-member_Brown.png` (32 x 33).

This list is written from the files in the repository. If you add or rename an icon, update the tables below.

## IncidentIcons (33)

| Icon | File |
|---|---|
| <img src="IncidentIcons/Animal.png" width="32" height="32" alt=""> | `Animal.png` |
| <img src="IncidentIcons/Area%20Command.png" width="32" height="32" alt=""> | `Area Command.png` |
| <img src="IncidentIcons/Area%20Command%20Post.png" width="32" height="32" alt=""> | `Area Command Post.png` |
| <img src="IncidentIcons/Blockage-STOP.png" width="32" height="32" alt=""> | `Blockage-STOP.png` |
| <img src="IncidentIcons/CAP%20Asset%20Report.png" width="32" height="32" alt=""> | `CAP Asset Report.png` |
| <img src="IncidentIcons/CAP%20Repeater.png" width="32" height="32" alt=""> | `CAP Repeater.png` |
| <img src="IncidentIcons/CLUE.png" width="32" height="32" alt=""> | `CLUE.png` |
| <img src="IncidentIcons/Command%20Post.png" width="32" height="32" alt=""> | `Command Post.png` |
| <img src="IncidentIcons/Crash%20Site.png" width="32" height="32" alt=""> | `Crash Site.png` |
| <img src="IncidentIcons/ELT%20Signal.png" width="32" height="32" alt=""> | `ELT Signal.png` |
| <img src="IncidentIcons/EMS.png" width="32" height="32" alt=""> | `EMS.png` |
| <img src="IncidentIcons/Electrical.png" width="32" height="32" alt=""> | `Electrical.png` |
| <img src="IncidentIcons/Emergency%20Operations%20Center.png" width="32" height="32" alt=""> | `Emergency Operations Center.png` |
| <img src="IncidentIcons/Fire.png" width="32" height="32" alt=""> | `Fire.png` |
| <img src="IncidentIcons/Flood.png" width="32" height="32" alt=""> | `Flood.png` |
| <img src="IncidentIcons/Hazard%2C%20Haz%20Materials.png" width="32" height="32" alt=""> | `Hazard, Haz Materials.png` |
| <img src="IncidentIcons/Hazard%2C%20Other.png" width="32" height="32" alt=""> | `Hazard, Other.png` |
| <img src="IncidentIcons/Helicopter%20Landing%20Zone.png" width="32" height="32" alt=""> | `Helicopter Landing Zone.png` |
| <img src="IncidentIcons/Incident%20Command%20Post%20-%20Other.png" width="32" height="32" alt=""> | `Incident Command Post - Other.png` |
| <img src="IncidentIcons/Incident%20Command%20Post.png" width="32" height="32" alt=""> | `Incident Command Post.png` |
| <img src="IncidentIcons/Initial%20Planning%20Point.png" width="32" height="32" alt=""> | `Initial Planning Point.png` |
| <img src="IncidentIcons/Joint%20Operations%20Center.png" width="32" height="32" alt=""> | `Joint Operations Center.png` |
| <img src="IncidentIcons/Multi-Agency%20Coordination%20Center.png" width="32" height="32" alt=""> | `Multi-Agency Coordination Center.png` |
| <img src="IncidentIcons/No%20Cellular%20Connection.png" width="32" height="32" alt=""> | `No Cellular Connection.png` |
| <img src="IncidentIcons/PLT%20SIgnal.png" width="32" height="32" alt=""> | `PLT SIgnal.png` |
| <img src="IncidentIcons/Placeholder%20Other.png" width="32" height="32" alt=""> | `Placeholder Other.png` |
| <img src="IncidentIcons/Reporting-Party.png" width="32" height="32" alt=""> | `Reporting-Party.png` |
| <img src="IncidentIcons/Staging%20Area.png" width="32" height="32" alt=""> | `Staging Area.png` |
| <img src="IncidentIcons/Structure%2C%20Damaged.png" width="32" height="32" alt=""> | `Structure, Damaged.png` |
| <img src="IncidentIcons/Structure%2C%20Destroyed.png" width="32" height="32" alt=""> | `Structure, Destroyed.png` |
| <img src="IncidentIcons/Structure%2C%20Failed.png" width="32" height="32" alt=""> | `Structure, Failed.png` |
| <img src="IncidentIcons/Structure%2C%20No-Damage.png" width="32" height="32" alt=""> | `Structure, No-Damage.png` |
| <img src="IncidentIcons/Transportation%2C%20Route%20Block.png" width="32" height="32" alt=""> | `Transportation, Route Block.png` |

## UserIcons (95)

File names follow `<role>_<color>.png`. Roles:

- `team-member` (17 colors)
- `team-lead` (17 colors)
- `non-gps-team-member` (17 colors)
- `non-gps-team-lead` (10 colors)
- `rto` (17 colors)
- `sniper` (17 colors)

Which role/color combinations exist (a thumbnail means the file exists, `-` means it does not):

| Color | `team-member` | `team-lead` | `non-gps-team-member` | `non-gps-team-lead` | `rto` | `sniper` |
|---|---|---|---|---|---|---|
| Black | <img src="UserIcons/team-member_Black.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Black.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Black.png" width="24" height="24" alt="yes"> | - | <img src="UserIcons/rto_Black.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Black.png" width="24" height="24" alt="yes"> |
| Blank | <img src="UserIcons/team-member_Blank.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Blank.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Blank.png" width="24" height="24" alt="yes"> | - | <img src="UserIcons/rto_Blank.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Blank.png" width="24" height="24" alt="yes"> |
| Blue | <img src="UserIcons/team-member_Blue.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Blue.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Blue.png" width="24" height="24" alt="yes"> | - | <img src="UserIcons/rto_Blue.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Blue.png" width="24" height="24" alt="yes"> |
| Brown | <img src="UserIcons/team-member_Brown.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Brown.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Brown.png" width="24" height="24" alt="yes"> | - | <img src="UserIcons/rto_Brown.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Brown.png" width="24" height="24" alt="yes"> |
| Cyan | <img src="UserIcons/team-member_Cyan.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Cyan.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Cyan.png" width="24" height="24" alt="yes"> | - | <img src="UserIcons/rto_Cyan.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Cyan.png" width="24" height="24" alt="yes"> |
| Dark Blue | <img src="UserIcons/team-member_Dark%20Blue.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Dark%20Blue.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Dark%20Blue.png" width="24" height="24" alt="yes"> | - | <img src="UserIcons/rto_Dark%20Blue.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Dark%20Blue.png" width="24" height="24" alt="yes"> |
| Dark Green | <img src="UserIcons/team-member_Dark%20Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Dark%20Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Dark%20Green.png" width="24" height="24" alt="yes"> | - | <img src="UserIcons/rto_Dark%20Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Dark%20Green.png" width="24" height="24" alt="yes"> |
| Green | <img src="UserIcons/team-member_Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Green.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Green.png" width="24" height="24" alt="yes"> |
| Grey | <img src="UserIcons/team-member_Grey.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Grey.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Grey.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Grey.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Grey.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Grey.png" width="24" height="24" alt="yes"> |
| Magenta | <img src="UserIcons/team-member_Magenta.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Magenta.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Magenta.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Magenta.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Magenta.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Magenta.png" width="24" height="24" alt="yes"> |
| Maroon | <img src="UserIcons/team-member_Maroon.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Maroon.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Maroon.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Maroon.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Maroon.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Maroon.png" width="24" height="24" alt="yes"> |
| Orange | <img src="UserIcons/team-member_Orange.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Orange.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Orange.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Orange.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Orange.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Orange.png" width="24" height="24" alt="yes"> |
| Purple | <img src="UserIcons/team-member_Purple.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Purple.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Purple.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Purple.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Purple.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Purple.png" width="24" height="24" alt="yes"> |
| Red | <img src="UserIcons/team-member_Red.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Red.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Red.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Red.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Red.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Red.png" width="24" height="24" alt="yes"> |
| Teal | <img src="UserIcons/team-member_Teal.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Teal.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Teal.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Teal.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Teal.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Teal.png" width="24" height="24" alt="yes"> |
| White | <img src="UserIcons/team-member_White.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_White.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_White.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_White.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_White.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_White.png" width="24" height="24" alt="yes"> |
| Yellow | <img src="UserIcons/team-member_Yellow.png" width="24" height="24" alt="yes"> | <img src="UserIcons/team-lead_Yellow.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-member_Yellow.png" width="24" height="24" alt="yes"> | <img src="UserIcons/non-gps-team-lead_Yellow.png" width="24" height="24" alt="yes"> | <img src="UserIcons/rto_Yellow.png" width="24" height="24" alt="yes"> | <img src="UserIcons/sniper_Yellow.png" width="24" height="24" alt="yes"> |

`non-gps-team-lead` has no Black, Blank, Blue, Brown, Cyan, Dark Blue, Dark Green variants.
