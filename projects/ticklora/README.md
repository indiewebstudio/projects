# Ticklora

Ticklora is a date-and-time toolkit for everyday planning and technical conversions. It includes calendar arithmetic, time-zone and meeting tools, shift schedules, countdowns, clocks and timestamp/format utilities, with reference pages for calendars, cities and holidays.

[Official website](https://ticklora.com/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Start from the planning question

Choose a date tool for a deadline, a meeting tool for shared availability or a calendar/shift tool for a repeating plan. Enter the relevant zone and date together when a time is involved: the same cities can have different offsets in different weeks.

For a shift schedule, anchor the start to cycle day 1, set the pattern and shift times, verify a known date and then export ICS/CSV or print. A wrong cycle anchor shifts the whole schedule even if the pattern is correct.

## Treat daylight saving as part of the input

The time-zone converter resolves a wall-clock time in the source zone. Around a clock change, that time can be skipped or occur twice. The reviewed interface flags the condition and can ask which occurrence is intended. Use the date-specific result rather than assuming a permanent hour difference between cities.

For a recurring meeting, inspect dates on both sides of clock changes; different countries do not necessarily change on the same day.

## Date and timestamp questions

**Is a Unix timestamp always milliseconds?** No. Seconds, milliseconds and higher precision values need the correct unit. Select the matching converter.

**Does Business Days mean every official workday everywhere?** No. Check weekend choices and any holiday coverage offered by that specific tool.

**Will a shared countdown keep its label private?** No. Values encoded in a shareable URL can be seen by anyone who receives it.

## Capabilities in the reviewed source

- Age, date difference, business day/hour and deadline calculations.
- World clocks, time-zone conversions and meeting planning with DST handling.
- Calendar, recurring-date and shift-pattern generators, including shift ICS/CSV exports.
- Countdowns, timers and duration calculations.
- Unix/epoch, date-format, Excel-date, ISO-duration and identifier timestamp utilities.
- Calendar, city-time and holiday reference pages generated from checked-in/build-time data.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Date Calculators

| Tool | Purpose |
| --- | --- |
| [Age Calculator](https://ticklora.com/age-calculator/) | Calculate age in years, months, and days. |
| [Date Difference](https://ticklora.com/date-difference/) | Find the time between two dates. |
| [Add / Subtract Days](https://ticklora.com/add-subtract-days/) | Add or subtract days, weeks, months, or years. |
| [Business Days](https://ticklora.com/business-days-calculator/) | Count weekdays between dates. |
| [Business Days From a Date](https://ticklora.com/business-days-from-date/) | Find the date 10 business days from today, or a 7–10 day window. |
| [Business Hours](https://ticklora.com/business-hours-calculator/) | Count only working hours between two dates and times. |
| [Week Number](https://ticklora.com/week-number-calculator/) | Find the ISO week number for any date. |
| [Weekday Finder](https://ticklora.com/day-of-the-week/) | Find the day of the week for any date. |
| [Day of Year](https://ticklora.com/day-of-year/) | Find the day number of the year for any date. |

### Time Tools

| Tool | Purpose |
| --- | --- |
| [World Clock](https://ticklora.com/world-clock/) | See the current time in cities around the world. |
| [World Clock Wall](https://ticklora.com/world-clock-wall/) | A full-screen wall of clocks for a second monitor or office TV. |
| [Time Zone Converter](https://ticklora.com/time-zone-converter/) | Compare times across locations. |
| [Flight Arrival Time](https://ticklora.com/flight-arrival-calculator/) | Local arrival time for a flight across time zones. |
| [DST Checker](https://ticklora.com/daylight-saving-time/) | See when the clocks change, and how time differences shift. |
| [Sun & Moon](https://ticklora.com/sunrise-sunset-moon-phase/) | Sunrise, sunset, twilight and the Moon’s phase for any place. |
| [Event Time Announcer](https://ticklora.com/event-time/) | Share one link that shows an event in everyone’s own time zone. |
| [Meeting Planner](https://ticklora.com/meeting-planner/) | Find working hours that overlap across cities. |
| [Meeting DST Checker](https://ticklora.com/recurring-meeting-dst-checker/) | When a weekly meeting shifts for colleagues abroad. |
| [Time Duration](https://ticklora.com/time-duration-calculator/) | Find the time between two clock times. |
| [Work Hours](https://ticklora.com/work-hours-calculator/) | Add up a week of shifts, breaks and overtime. |
| [Decimal Hours](https://ticklora.com/decimal-hours-converter/) | Convert 2.07 hours to hours, minutes and seconds, and back. |
| [Time Adder](https://ticklora.com/add-time-calculator/) | Add up a list of durations such as 1:25 + 0:47. |
| [What Time Can I Leave?](https://ticklora.com/workday-end-calculator/) | Find when your workday ends, breaks included. |
| [Playback Speed](https://ticklora.com/playback-speed-calculator/) | How long a video, course or podcast takes at 1.5× or 2×. |
| [Stopwatch](https://ticklora.com/stopwatch/) | Time anything, with laps. |

### Calendars

| Tool | Purpose |
| --- | --- |
| [Monthly Calendar](https://ticklora.com/monthly-calendar/) | Browse dates by month and year. |
| [Yearly Calendar](https://ticklora.com/yearly-calendar/) | See all twelve months of a year at once. |
| [Printable Calendar](https://ticklora.com/printable-calendar/) | Print a month or a full year on A4 or US Letter. |
| [Calendar Repeat Finder](https://ticklora.com/calendar-repeat-finder/) | Years with the same calendar, and when a date is on a Saturday again. |
| [Recurring Dates](https://ticklora.com/recurring-date-generator/) | List every 2nd Tuesday, last Friday or every 10 days. |
| [Shift Schedule](https://ticklora.com/shift-schedule-generator/) | Turn a repeating shift pattern into a calendar. |

### Countdowns

| Tool | Purpose |
| --- | --- |
| [Countdown Timer](https://ticklora.com/countdown-timer/) | Set a duration and count it down. |
| [Days Until](https://ticklora.com/days-until/) | Count down to an important date. |
| [Birthday Countdown](https://ticklora.com/birthday-countdown/) | See how many days until the next birthday. |
| [Milestone Calculator](https://ticklora.com/milestone-calculator/) | When you reach 10,000 days, 1,000 weeks or a billion seconds. |

### Timestamps & Formats

| Tool | Purpose |
| --- | --- |
| [Unix Timestamp Converter](https://ticklora.com/unix-timestamp-converter/) | Convert Unix timestamps to dates and back. |
| [Epoch Clock](https://ticklora.com/epoch-clock/) | A live Unix timestamp that updates every moment. |
| [Batch Timestamp Converter](https://ticklora.com/unix-timestamp-batch-converter/) | Convert many timestamps at once and export CSV. |
| [Date Format Converter](https://ticklora.com/date-format-converter/) | Convert date strings between formats and time zones. |
| [Excel Date Converter](https://ticklora.com/excel-date-converter/) | Turn Excel serial numbers like 45658 into dates, and back. |
| [Nanoseconds Converter](https://ticklora.com/nanoseconds-converter/) | Convert huge numbers of nanoseconds to days and years, exactly. |
| [ISO 8601 Duration](https://ticklora.com/iso-8601-duration-converter/) | Read and write ISO 8601 durations such as PT1H30M. |
| [UUID Timestamp Decoder](https://ticklora.com/uuid-timestamp-decoder/) | Read the creation time inside a UUID v1, v6, v7 or ULID. |

## Access and data processing

The reviewed tools are free and account-free. Some tools offer downloads or shared links; format support varies by tool.

Calculations are client-side. Selected preferences use local storage, and shift schedules are saved only with the explicit save-on-device action. Sun & Moon can request location after a user action. Some shared links place dates or labels in the URL, making them visible to recipients. Hosting logs are outside this source review.

## Limitations

- Time-zone results depend on browser time-zone data and the selected date.
- Repeated and non-existent wall-clock times around DST need explicit interpretation.
- Holiday coverage, regions and reference years come from the supplied/generated data; they are not a guarantee of employer or local closure rules.
- Calendar-day arithmetic differs from dividing elapsed milliseconds by 24 hours across DST.
- Saved local preferences and schedules are not synchronized accounts.

## Official references

- [Official website](https://ticklora.com/)
- [Calendars](https://ticklora.com/calendar/)
- [City times](https://ticklora.com/time/)
- [Public holidays](https://ticklora.com/holidays/)
- [Privacy](https://ticklora.com/privacy/)

## Review evidence

- Repository `ticklora`, revision `99de495d4fd7c711875732214f6885f19e16bf8a`: `scripts/tools/index.mjs`, `public/js/registry.js`, `public/js/datetime.js`, `public/js/shifts.js`, `public/privacy/index.html`, `public/time-zone-converter/index.html`, `public/shift-schedule-generator/index.html`, `scripts/holidays/generate.py`.

The current generated tool registry was matched to local pages and checked against date/time and shift implementations. Reference libraries are represented by their hubs rather than thousands of duplicate tool records. Holiday source/build logic was inspected, but no refresh was run.
