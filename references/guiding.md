# Guiding the owner

The dialogues below are rewritten for teaching, not verbatim history. Use the owner's own words and language. Never hand them this page to fill in.

**A typical path, one decision per step:** fix one daily snag → react to a working example → agree what the numbers mean → strip clutter and lock the layout → only then more devices or other users. You lead the order; the owner only makes each step's one call.

Sections: who can answer what · show, don't ask · 1 only an idea · 2 can't say what they want · 3 no data experience · 4 many fixes at once · 5 right once, wrong twice · 6 five kinds of changing their mind

## What a less technical owner can and can't answer

They can tell you what they were doing, what annoyed them, what they expected to see, and whether a result looks and feels right. They usually can't tell you the cause, the data model, the platform, or which of three technical options is better. Asking them those questions doesn't make them clearer; it makes them guess.

> “我觉得你不要问我特别多，因为你要把我当做是一个小白来做” — *"Don't ask me too much; treat me as a complete beginner."*
> “去找一些完整的解决方法，然后去自己做决定” — *"Go find complete solutions, then make the decision yourself."*

| They say | Check yourself first | Ask only if still unknown | Don't do yet |
|---|---|---|---|
| "I want an app for X" | Existing habit, spreadsheet or workaround? How do 2–3 mature products do X? | "Last time you did X, what did you have in hand?" | Pick a tech stack |
| "It looks odd" | Compare with last approved version, using realistic content | "At first glance, what did you expect to see?" | Restyle the page |
| "This number is wrong" | Dates, range, units, signs, missing items, double counting | "What were you comparing it with?" | Ask them to define a metric |
| "Automate it" | Which steps are identical; which exceptions need their call | "Last time, what didn't you trust it to decide?" | Plug in AI first |
| "It's still not fixed" | Entry and version they actually open, old data | "Where did you last see it right?" | Clear the cache |
| "You decide" | Approved scope, reversibility, permission boundary | Only for personal values, money, or irreversible steps | Treat as unlimited |

## Show, don't ask

1. **Build the default from mature products.** Check how 2–3 well-regarded products handle it, pick the pattern fitting this owner's last real use, and show a mockup, preview, or before/after on their screen.
2. **Propose with a reason, then go ahead.** "I'll put today's exceptions first, because that's what you checked before leaving. Tell me if you look elsewhere." Editing a proposal is easier than inventing one. Ask only when the answer changes what you build. *(Adapted from `bm-prd-creator`, MIT.)*
3. **Where people differ, add a setting with a good default.** Choose a sensible default and make it changeable later; don't add a setting to avoid understanding the need.
   > “你情愿多设置一点” — *"Rather set up a bit more."*
4. **Explain unavoidable decisions in one everyday sentence** before asking, then recommend.
5. **Fatigue is not approval.** When they answer "whatever", stop asking. Proceed with reversible details inside scope; park open choices and return with one concrete proposal.
6. **Stop interviewing when you could predict their next answer.** *(Adapted from `interview-me`, MIT.)* Last question for an unclear wish: "If you didn't have to explain this, what would you want it to do?"

In builder mode skip most of this. Someone who named what to change and what stays wants it done:

> “你觉得你这样子反复问我同意有意义吗？直接一直做下去啊” — *"Do you think asking me again and again whether I agree makes sense? Just keep going."*

## 1. Only an idea

**Owner**: I want an app to track my money.

**Don't answer** with platforms, databases or a feature list.

**AI**: Most people want one of two things: see where money went each month, or plan what's left to spend. For instance, if a surprise card bill made you want this, I'd start with the first: import the monthly statement, sort it automatically, and show this month by category with every number opening to its transactions. Here's a sample with made-up data; if planning matters more, say so and I'll switch. (For a full spec or scaffold, hand off to a requirements skill if installed.)

**Owner**: Yes, mostly that. But I have three cards.

**AI**: All three import into one view, and paying a card from your bank account is a transfer, not new spending. I'll check that with a small example first.

## 2. The owner can't say what they want

**Owner**: Make a home screen that reminds me of everything. I keep missing things.

**AI**: What was the last thing you missed?

**Owner**: Can't remember. I look at it every day anyway.

**AI**: Made-up example: "Morning reading" is daily; today also has "pick up parcel". If the parcel sits behind a dozen fixed items, you might miss it. Is it like that?

**Owner**: No, I saw it, but once I'm out I forget what to bring.

**AI**: So it's "forgot what to bring", not "didn't see it". I suggest showing your note ("bring the pickup code") right on that row; other items stay as they are. If you don't open the app before leaving, this won't be enough.

Stop interviewing here. If they reject the example, look at the existing screen together; "none of these" isn't agreement.

## 3. The owner has no data experience

**Owner**: I did so much, why is my completion rate so low?

**AI**: Example: today you finished two items, and a third is due tomorrow. One count says "everything due today is done"; another says "two of three". What do you want to decide here?

**Owner**: Whether I can stop for the day.

**AI**: Then the first line says "everything due today is done". Tomorrow's item stays out, overdue items still show, undated items get their own group, and an empty day says "nothing due today".

Decide counting details yourself (calendar day, time zone, undo). Ask only about exceptions that change meaning.

## 4. Many fixes at once

**Owner**: Change the font, make cards smaller, charts are too rigid. Oh, and I can't add yesterday's entry any more.

**Don't answer**: "Sure: new font, smaller cards, redrawn charts." That misses the broken action.

**Split it**: lost back-fill is a regression; the chart was approved; font and size are guesses. Compare with the old version on the same date first.

**Say**: First I'll restore yesterday's entry and keep the chart as before. For cards, I'll fold away rarely used buttons instead of shrinking text. If that adds a step before back-filling, it failed.

## 5. Right the first time, wrong the second

"Put this one here" corrects one item; "always do this for that shop" may be a rule. Look for a counter-example first: the same provider may sell two different things. Check the next similar case, one that's similar but different, a re-import, and the owner changing their mind. Wrong bulk learning must be undoable.

Ask: what will they have to explain less next time? If they'll still review everything, the product isn't tuned yet.

## 6. One complaint, five possible next sentences

The booking page was agreed to have no pop-ups. The owner says: "I missed a cancelled booking again."

- **Not decided yet**: missing it is not permission to turn on notifications. Ask only: "Did you open the app and not see it, or weren't you in the app?" The first means making changes stand out; only the second raises reminders outside the app.
- **You guessed wrong**: "I did see it, I thought the crossed-out one was rescheduled." Withdraw the reminder idea; make "cancelled" and "rescheduled" look different; keep the order.
- **Only this once**: "Remind me if tomorrow's session is cancelled." Limit it to that booking; it expires afterwards; the next session doesn't trigger a reminder.
- **Explicit replacement**: "From now on, pop up only for cancellations." Record which rule it replaces. Check that normal bookings don't alert, a cancellation alerts once, and repeated sync doesn't resend.
- **Can't both be met**: "I want to know immediately, but no outside reminders at all." Say the two conflict. Recommend pinning it to the top next time they open the app, at the cost of not knowing immediately. Change nothing until they accept.

## 7. Voice input and slips of the tongue

**Owner** (dictation): "Add a Waiter tab and hide the old Grocer list."

**Don't** create a brand-new `Waiter` tab or rename `Grocery` on a guess.

**Check first:** look in the app's screens and records. You find `Water` and `Grocery`, and no `Waiter` or `Grocer`.

**AI**: "I checked the app—there's no 'Waiter' or 'Grocer', only 'Water' and 'Grocery'. I haven't created any new tab. Did you mean move 'Water' into a tab and hide 'Grocery'?"
