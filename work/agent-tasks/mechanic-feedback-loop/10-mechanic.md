# Mechanic Output

Observed workflow:
- landing, registration, dashboard, and vehicle detail flows render cleanly and the overall visual direction fits an automotive maintenance app
- the vehicle detail page shows service history and upcoming schedule items in a usable structure

What feels realistic:
- parts tied to a single maintenance event is the right model for real repair work
- preventive schedule items by mileage make sense for enthusiast-owned vehicles
- the language is mostly practical rather than generic productivity jargon

What is missing or awkward:
- the vehicle detail page does not immediately tell me how far a planned service is from current mileage; target mileage alone forces mental math
- part entries hide useful recall details like replacement mileage notes, which are often what you need when comparing failure history
- service history cards would be more useful if they surfaced who performed the work in a more natural way than a muted "Shop" line

Priority fixes:
- show due/due-soon mileage delta directly on schedule items and dashboard summaries
- surface part replacement mileage and notes on the event history cards
- improve maintenance card labels so the performer context reads more naturally

Next step:
Planner should turn this into the narrowest high-value implementation slice for the first iteration.
