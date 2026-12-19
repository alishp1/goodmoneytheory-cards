import json, sys
sys.path.insert(0, '/mnt/project-files/tools/cards')
import styles
OUT = '/mnt/project-files/posts/dec19_discipline/'
cards = [
 ("d01_bank_account", "Your bank account doesn't care how tired you were. It only remembers what you spent.",
  "I've had weeks where I felt like I earned every little treat. My statement never saw it that way. It just added them up."),
 ("d02_store_today", "Discipline is remembering what you want next year while you're standing in a store today.",
  "Most of my money decisions don't happen at a desk with a spreadsheet. They happen in a checkout line, in about four seconds."),
 ("d03_just_this_once", "Most people don't have a money problem. They have a \"just this once\" problem that happens every week.",
  "One takeout, one small order, one quick upgrade. None of them feel big. Together they're a bill nobody planned for."),
 ("d04_budget_march", "Motivation gets you to make a budget. Discipline gets you to open it again in March.",
  "Every January a lot of us build the perfect plan. The real test is the boring Tuesday two months later when nobody's watching."),
 ("d05_perfect_month", "Stop waiting for a perfect month to start saving. There is no perfect month. There's just this one.",
  "There's always a birthday, a repair, a holiday. I stopped waiting for a quiet month because it never showed up. Small and now beats big and someday."),
 ("d06_tight_money_habits", "The habits you build when money is tight are the ones that protect you when money is good.",
  "I think the lean months teach you more than the good ones. If you can stay careful with a little, you'll know what to do with more."),
 ("d07_looking_rich", "Looking rich costs a lot. Feeling secure costs a lot less.",
  "Nobody sees your emergency fund. Nobody claps for a paid-off card. But that quiet feeling at night is worth more than anything people can see."),
 ("d08_small_no", "If you can't say no to small expenses, big goals will always feel far away.",
  "The big goals don't fail in one day. They leak out slowly, a few dollars at a time, until the goal feels impossible."),
 ("d09_i_deserve_this", "Your future self is paying for every \"I deserve this\" you say today.",
  "You do deserve nice things. I just try to ask whether future me agrees before I tap the button."),
 ("d10_comparison", "Comparison is the fastest way to spend money you don't have on a life that isn't yours.",
  "Half of what I used to want, I only wanted because someone else had it. Once I noticed that, a lot of spending just stopped."),
 ("d11_boring_decision", "Nobody becomes disciplined in one day. You get there one boring decision at a time.",
  "It's packing lunch, skipping the extra subscription, checking the balance before the weekend. Nothing exciting. That's exactly why it works."),
 ("d12_scary_balance", "If checking your bank balance feels scary, that's your sign to start, not to look away.",
  "I used to avoid opening the app on bad weeks. Not looking never made the number better. Looking was the first step that did."),
 ("d13_decide_first", "The goal isn't to never spend. The goal is to never spend without deciding first.",
  "I don't believe in living miserable to save money. I just want every dollar to leave on purpose, not by accident."),
 ("d14_fewer_apps", "You don't need more motivation. You need fewer apps that make buying things this easy.",
  "One-tap checkout is designed to skip the part where you think. Deleting a saved card did more for me than any pep talk."),
 ("d15_quiet_progress", "Quiet progress is still progress. Not everything you build has to be posted.",
  "Paying down a card, building a small cushion, finally saying no. None of it looks good online. All of it counts."),
 ("d16_earn_keep", "Your income is what you earn. Your discipline is what you keep.",
  "I've seen people on big salaries live paycheck to paycheck and people on modest pay sleep fine. The gap is usually habits, not luck."),
 ("d17_small_vote", "Every impulse buy you skip is a small vote for the person you're trying to become.",
  "You won't feel it the first time. Or the tenth. But one day you look back and realize you've become a different kind of person with money."),
 ("d18_bad_with_money", "Stop telling yourself you're bad with money. You just haven't practiced being good with it yet.",
  "Nobody is born knowing how to budget. Most of us were just never taught. That's a skill gap, not a personality flaw."),
 ("d19_lucky_consistent", "The people who look lucky with money usually just stayed consistent when it was boring.",
  "From the outside it looks like one big break. Up close it's years of the same small choices nobody noticed."),
 ("d20_bad_days_plan", "A plan you follow on bad days beats a perfect plan you only follow on good days.",
  "My money plan is simple on purpose. If it only works when I'm motivated, it doesn't really work."),
]
caps = {}
for i, (name, text, cap) in enumerate(cards):
    styles.onliner(OUT + name + '.png', text, theme='dark')
    caps['dec19_disc_' + name] = cap
json.dump(caps, open(OUT + 'captions.json', 'w'), indent=1)
json.dump([dict(id='dec19_disc_'+n, file=n+'.png', text=t, caption=c) for n,t,c in cards], open(OUT + 'cards.json', 'w'), indent=1)
print('ok', len(cards))
