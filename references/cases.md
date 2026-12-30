# Cases and the owner's words

These come from one owner building a personal life-and-money tracking app with AI agents over several months. "Clue" summarizes their feedback; the rest is advice distilled from it, not a record of what shipped. "Elsewhere" shows the same pattern in another kind of app. Jump to the problem you have: 1 link instead of rebuild · 2 plan ahead vs fake ahead · 3 page restarts · 4 looks stiff · 5 new feature, layout fixed · 6 partial sync · 7 transfers vs spending · 8 make next time simpler · 9 invented conclusions · 10 feature shown, result unchanged · the owner's words.

## 1. Wanted a calendar link, not another calendar

**Clue |** An existing tool already handles editing; only today's view is needed here, next to the daily goals, with past events still visible in reviews.
**Trade-off |** Separate where it's edited, where it's viewed, what's shown and what's kept. Show exceptions read-only from the existing source; folding is not deleting.
**Check first |** One daily repeat, one one-off change, one empty day. A disconnected source must not report "nothing today".
**Elsewhere |** A recipe app may only need to show what's missing from the shopping list, not a new pantry editor.

## 2. Plan tomorrow's goals, but not tomorrow's mood

**Clue |** The owner wanted to plan ahead, yet not fill in tomorrow's events in advance; both used one date picker.
**Trade-off |** Rules follow the action, not the page: can plan, can back-fill, view only. Planning must not allow faking completion.
**Check first |** Back-fill yesterday, complete today, plan tomorrow, try marking tomorrow done; reopen after midnight.
**Elsewhere |** A booking can be made ahead; "arrived" can't be filled in ahead.

## 3. One tap, and the whole page seems to restart

**Clue |** Moving a finished item made the whole page refresh; after another fix the weather and back-fill entry disappeared.
**Trade-off |** What was approved is not just a picture but the rhythm of using it. Compare the same action before and after.
**Check first |** Mid-page, with unsaved text, complete a neighbouring item and undo; check scroll, focus, draft and the back-fill entry.
**Elsewhere |** Archiving one email must not lose the draft open next to it.

## 4. Looks stiff: useless content, or space split wrongly?

**Clue |** The photo wall was crowded by tools, a shrunk heatmap lost its meaning, and hard-to-explain numbers filled space. The owner didn't ask for bigger cards.
**Trade-off |** For each block, finish "after looking at it, I can…". Move valuable content; don't fill with decorative numbers.
**Check first |** Short and long text, sparse and dense dates, landscape and portrait photos, small and large sizes.
**Elsewhere |** On a running app the owner wants the route; buttons must not cover the turns.

## 5. A new feature, but the tuned home screen must not move

**Clue |** A new spending card is welcome, but whether it goes on the home screen is the user's call.
**Trade-off |** Three decisions: the capability exists, the new-user default, the existing user's layout. Offer it in the card library; don't rearrange existing screens.
**Check first |** Save a non-default layout with hidden cards; after upgrade, order, size and hidden state are identical and the new card isn't added automatically.
**Elsewhere |** A new read-aloud tool shouldn't rearrange existing toolbars.

## 6. The layout synced, so why doesn't it count as synced?

**Clue |** Layout synced first; photos and the weather location didn't.
**Trade-off |** Work backwards from "can I pick up on another device?": records, media, account preferences, device-only settings.
**Check first |** Change something on each device, one offline, then reconnect; show the real photo, not a placeholder; another identity can't see it.
**Elsewhere |** Learning progress follows the account; the chosen speaker needn't.

## 7. One card's view, or all accounts together?

**Clue |** Card repayments must not hide card spending; viewing one card must show all its transactions.
**Trade-off |** Separate "is this row visible" from "is this new spending". A 30 purchase repaid from another own account is still 30 spent overall, and shows as a transfer on each account.
**Check first |** Only one side imported, both sides, reversed import order, two real purchases of the same amount on the same day, re-import and undo.
**Elsewhere |** Copying photos to a shared album doesn't mean new photos were taken.

## 8. Don't help every time; make next time simpler

**Clue |** A weekly review queue existed, but the real habit was importing statements once a month and clearing a few exceptions.
**Trade-off |** Ask when it starts, how often and when it's done. Fixed rules first, confirmed preferences reused, AI only for the uncertain rest. One correction isn't a permanent rule.
**Check first |** Compare two cycles: repeated questions, wrong automatic decisions, items still picked by hand. Fewer actions but more wrong decisions doesn't pass.
**Elsewhere |** Sorting courses each term shouldn't mean reconfirming them every week.

## 9. Sounds reasonable, but invents a conclusion

**Clue |** Details were verified but the summary still said unverified; a personal gripe was inflated into a social claim.
**Trade-off |** Label what the person said, what can be checked and what the AI inferred. Allow no analysis at all when that's what they want.
**Check first |** After changing a detail's status, recheck every summary. Without a source, don't add causes.
**Elsewhere |** One customer calling checkout slow doesn't make the whole store's service broken.

## 10. The feature appeared, but the owner's result didn't change

**Clue |** The new setting showed in the preview, but the sorting had only run on a copy.
**Trade-off |** Trace one harmless marker through version, entry, storage, execution and reopening. Don't present a test result as done in the owner's own data.
**Check first |** New screen with old data, upgrade from an old install, reopening. Reconcile against the full request, not only the last issue.
**Elsewhere |** A new email template in the preview doesn't mean existing drafts use it.

## 11. Voice input and slips of the tongue

**Clue |** Dictation turned an existing screen or item name into a sound-alike word; guessing created a duplicate.
**Trade-off |** Check source files, screens, and records first. Confirm one clear match in context; if it can't be resolved to one (none or multiple matches), ask once (overriding Builder mode's no-confirmation default) and pause the related change until answered. Never create a record from an unmatched name.
**Check first |** One exact match, one homophone, one genuinely new name.
**Elsewhere |** Voice-adding a task under a mangled project name must not create a new project.

## The owner's words behind the most common rework

Verified fragments of the source owner's words, in the original Chinese with a translation. They belong to their context; they are not instructions for the current owner.

| Pattern | In their words | What to check before the next change |
|---|---|---|
| "Done" that wasn't | “没看到本地预览的任何变化，你到底更新了没有” — *"I see no change in the local preview. Did you actually update it?"* | Version, entry, old data, which copy |
| Change one thing, break another | “你不只是删除了下面那排，你还把文字等位置改了！” — *"You didn't just delete that row, you moved the text too!"* | Side-by-side with the approved screenshot |
| Forgetting earlier requests | “我跟你说一点，你就机械地改一点，然后就把之前的也全部忘掉。” — *"I tell you one thing, you change that one thing, and forget everything before."* | Reread the owner's words before planning |
| Asking instead of deciding | “以后不要让我 A/B 选 A 或 B” — *"Don't make me choose between A and B."* | One recommendation with its cost |
| Building without evaluating | “以后先判断每一步需不需要，不需要的直接不做。” — *"First judge whether each step is needed; if not, don't do it."* | Effort against value; mature solution first |
| Executing without questioning | “你必须分析一下这个做是否合理。如果不合理，你要给我建议” — *"You must analyse whether it makes sense. If it doesn't, advise me."* | Does the request serve the need? |
| Half-switched languages | “模板是中文,里面内容也要是中文啊” — *"The template is Chinese, so the content must be Chinese too."* | Every string, sample and screenshot |
| Partial sync | “结构同步了，但是照片墙里的照片没有同步。” — *"The structure synced, but the photos didn't."* | The full sync list on two devices |
| Numbers that don't add up | “周度、日度、月度它们都是隔开的，不是说每一周加起来就是月度” — *"Weekly, daily and monthly are separate; weeks don't add up to the month."* | The real meaning of each period |
| Thin briefs to other agents | “派活一定要让他们自己也去读项目背景，有综合的理解才行” — *"Workers must read the project background and understand the whole picture."* | The brief carries words, rules, skills and acceptance |
| Pushing the testing back | “你那边能做所有检查一定要做完，然后才发给我做确认。” — *"Finish every check you can do before sending it to me to confirm."* | The pre-delivery check, run by you |
| Mixing projects | “我的 profile，还有这个 Life Ledger 里的这个项目，你怎么把它混为一谈了呀？” — *"How could you mix up my profile and this project?"* | Each project's content stays in that project |
