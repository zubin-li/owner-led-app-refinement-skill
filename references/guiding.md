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
| "I want an app for X" | Is there an existing habit, spreadsheet or workaround? How do two or three mature products do X? | "Last time you did X, what did you have in hand?" | Ask them to pick a tech stack |
| "It looks odd" | Compare with the last approved version, with realistic content | "At first glance, what did you expect to see?" | Restyle the whole page |
| "This number is wrong" | Dates, range, units, signs, missing items, double counting | "What were you comparing it with?" | Ask them to define a metric |
| "Automate it" | Which steps are identical every time; which exceptions need their judgement | "Last time, what didn't you trust it to decide?" | Plug in an AI service first |
| "It's still not fixed" | The entry and version they actually open, their old data | "Where did you last see it right?" | Tell them to clear the cache |
| "You decide" | What's approved, what's reversible, the permission boundary | Only when personal values, money or irreversible steps are involved | Treat it as unlimited permission |

## Show, don't ask

1. **Build the default from mature products.** Look at how two or three well-regarded products handle the same job, pick the pattern that fits this owner's last real use, and show it: a mockup, a preview, or a before/after on their own screen. People who can't describe what they want can usually point at what's wrong in something they can see.
2. **Propose with a reason, then go ahead.** "I'll put today's exceptions on the first line, because that's what you checked before leaving. If you look somewhere else first, tell me and I'll move it." Editing a proposal is far easier than inventing one, and seeing it is how they react. Ask only when the answer would change what you build. *(Adapted from `bm-prd-creator`, MIT.)*
3. **When people will genuinely differ, make it a setting with a good default.** What counts as income, whether rent is excluded: choose a sensible default and let it be changed later. Don't add a setting just to avoid understanding the need.
   > “你情愿多设置一点” — *"Rather set up a bit more."* (more options that can be switched off, instead of one person's choice hard-coded)
4. **Explain before any unavoidable decision, in one everyday sentence.** "Sync means your phone and laptop show the same records; it needs an online account, which can cost money." Then recommend.
5. **Fatigue is not approval.** If they start answering "whatever", stop asking. Carry on with reversible details inside the agreed scope using your defaults; park open product choices and come back with one concrete proposal they can try.
6. **Stop interviewing when you could predict their answer to your next question.** *(Adapted from `interview-me`, MIT.)* A useful last question for an unclear wish: "If you didn't have to explain this to anyone, what would you want it to do for you?"

In builder mode skip most of this. Someone who already said what to change and what must stay wants it done, not discussed:

> “你觉得你这样子反复问我同意有意义吗？直接一直做下去啊” — *"Do you think asking me again and again whether I agree makes sense? Just keep going."*

## 1. Only an idea

**Owner**: I want an app to track my money.

**Don't answer** with questions about platforms, databases or a feature list.

**AI**: Most people who start this want one of two things: to see where the money went each month, or to plan what they can still spend. You mentioned being surprised by your card bill, so I'd start with the first: import the monthly statement, sort it automatically, show this month by category with every number opening to its transactions. Planning can come later. Here's a version with made-up data; if planning matters more to you, say so and I'll switch.

**Owner**: Yes, mostly that. But I have three cards.

**AI**: Then all three import into one view, and paying off a card from your bank account is a transfer, not new spending. I'll check that with a small example before showing you.

The AI looked up how budgeting apps treat transfers instead of asking the owner.

## 2. The owner can't say what they want

**Owner**: Make a home screen that reminds me of everything. I keep missing things.

**AI**: What was the last thing you missed?

**Owner**: Can't remember. I look at it every day anyway.

**AI**: Let me try a made-up example. "Morning reading" happens every day; today there's also "pick up parcel". If the parcel sits behind a dozen fixed items, you might still miss it. Is that like what happened? It's fine if not.

**Owner**: No, I saw it, but once I'm out I forget what to bring.

**AI**: So it's "forgot what to bring", not "didn't see it". I suggest showing the note you already wrote, "bring the pickup code", right on that row; ordinary items stay as they are. If you don't open the app before leaving, this won't be enough.

Stop interviewing here. If they reject even the example, look at the existing screen together; "none of these" isn't agreement to a default.

## 3. The owner has no data experience

**Owner**: I did so much, why is my completion rate so low?

**AI**: Small example: today you finished two things, and a third isn't due until tomorrow. One way of counting says "everything due today is done"; another says "two out of three". When you open this, what do you want to decide?

**Owner**: Whether I can stop for the day.

**AI**: Then the first line says "everything due today is done". Tomorrow's item doesn't drag today down, anything overdue from yesterday still shows, undated items get their own group, and an empty day says "nothing due today" instead of a perfect score.

Decide the counting details yourself (calendar day or rolling 24 hours, time zone, undo). Ask only about an exception that changes the meaning and can't be inferred.

## 4. Many fixes at once

**Owner**: Change the font, make the cards smaller, the charts are too rigid. Oh, and I can't add yesterday's entry any more.

**Don't answer**: "Sure: new font, smaller cards, redrawn charts." That misses the broken action.

**Split it**: the lost back-fill is a regression; the chart was approved before; font and size are proposed fixes. Compare with the old version on the same date first.

**Say**: First I'll make sure you can add yesterday's entry again and the chart reads as before. For the cards, I'll fold away rarely used buttons instead of shrinking text. If that adds a step before back-filling, it failed.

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
