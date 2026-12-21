# When AI Can Do the Derivations, What Is Left for the Researcher?

English · [简体中文](MEMO.zh-CN.md)

*As told by Siyuan Ye · Interviewed by ChatGPT · Written and translated by Codex*

> In the five papers on Generalized Price Coordinates (GPC), Siyuan Ye and his AI collaborators explore how to measure price changes in shares and cash. In this interview, Ye describes how they chose their questions, where a physical analogy misled them and how he decided when to change course.

ChatGPT opened the interview by asking whether, as a PhD student and later as a postdoc, I’d already been in the habit of borrowing a physical picture from another field and trying a different set of variables.

I thought about it. No, I really hadn’t.

I trained as an experimental chemist. If there’s a connection between that training and my later work in mathematical finance, the funny thing is how long it took me to notice it. I’d already worked through quite a lot of mathematics with a language model when it struck me. How come I feel like I’m back in the lab?

As for why I started studying financial markets in the first place, that’s easy. I wanted to make money.

## A rising price on heavy volume

I was doing quantitative research for my own trading, looking for a little more alpha. My first conversations with ChatGPT about price and volume started with expressions any trader would recognize. Prices rise on heavy volume or on light volume. They fall on heavy volume or on light volume. Put those observations side by side and a question comes to mind. Why does it sometimes take so much trading to move a price up a dollar, while at other times a handful of trades will do it?

We put time on the horizontal axis and draw a candlestick for every minute or every day. It’s a convenient way to watch a market and trade in it. But why should the market run the way we draw our charts?

The model and I kept coming back to two questions. Could we set the time axis aside for a moment and find a different set of coordinates for price and volume? And if we did need a clock to tell us how far the market had moved, what should make it tick? In the same minute, hardly a share might trade in one market while shares change hands several times over in another. For the price movement we care about, how much “time” has passed in each?

I was working with GPT-6.2 then. GPT-6.3 Astra, the AI collaborator credited in the five working papers, came later.

Around then I’d been reading about the history of physics and mathematics, including why generalized coordinates came into use in analytical mechanics. One idea appealed to me. If a system’s motion is constrained, could we use those constraints when choosing the coordinates and save ourselves the trouble of carrying them through every subsequent calculation?

In a market, some of the easiest constraints to see are right there in the order book. Take Livermore’s idea that prices move along the line of least resistance. How many sell orders are sitting there? How much stock do buyers have to take off the book to push the price up another tick? Could we write down what resistance means, starting with the rules for matching individual orders?

I pictured a particle moving up and down. Buyers and sellers exert forces on it, and the order book and the trading rules constrain how it can move. I found myself thinking of a mass on a spring.

These were fragments of ideas. The model’s first substantial contribution was to work out which assumptions could fit together and express them as equations.

In the language we use today, suppose that during a continuous sweep of the book, the marginal price impact per share depends only on the current quote. We can then measure a price move in the shares traded along the way or in the money paid for them. On the share scale, buying one share takes us forward one unit. On the cash scale, spending one dollar takes us forward one unit. [Which order books let us do this?][1] That became one of the questions in the first GPC paper.

At the time, as soon as I had the formulas, I took them straight into the study of market crashes.

## When should the clock stop?

Sharp swings across several markets had made me uneasy about their stability. What if volatility forced a whole group of accounts to liquidate? Could that selling trigger a much larger fall? A trader who could see it coming would have an obvious advantage.

My first thought was simple. I sell one asset and use the proceeds to buy another. One price goes down and the other goes up. I rotate through my holdings. Someone else follows a different strategy and starts the rotation somewhere else. By the time everyone has had a turn, every asset has been through a decline. Could that be enough to shake confidence across the whole market?

But where was I going to get a measurement of “confidence”? And there was a gap in the argument. Every asset could have fallen at some point without all of them ending up down together.

We narrowed the question. Suppose fundamentals stay the same and money moves only between assets. By the end, for each asset separately, the dollars spent buying it exactly match the proceeds from selling it. Can every asset finish below its starting price?

The simplest model gave us an immediate no. On the cash scale, zero net dollars spent on each asset takes every reading straight back to zero. For prices to end up somewhere else, we had to find out what else was changing as the trades went through.

We allowed the impact of past trades to wear off. By the time you sell, some of the rise caused by an earlier purchase may already have dissipated. We found that for sufficiently small trades, you can plot an asset’s cumulative net dollar purchases against its gross dollar turnover. Provided the signed area under that curve is nonzero, its sign tells you which side of the starting price the asset will finish on.

The clearest example uses [three assets and nine equal-dollar transfers][3]. Fix what you sell, what you buy and how much money you move on each leg. For sufficiently small transfers, execute them in one order and all three prices fall. Start again from the same prices and reverse the order of the nine transfers. [All three prices rise.][4]

From that area calculation we went on to construct more extreme cases. Could ten assets all lose half their value? What would limit their ability to close at the daily price floor two days running? As we worked through these problems, something about my original physical picture began to bother me.

**Trading has stopped. Why is the price still drifting back on its own?**

Take the force off a damped spring and of course it will settle back toward equilibrium. For a while I could tell myself a plausible story about the market, too. Say I’m studying a big fund. Once the fund stops trading, retail investors might keep buying and push the price back up.

But now I’ve said two different things. The fund has stopped trading. Or the whole market has stopped trading. If the model contains no such retail activity and nothing in the order book has changed, why should a few minutes passing on the wall clock move the quote?

I raised the objection. In the [main model of the crash paper][2], we eventually tied recovery to the dollar volume actually traded in each asset. When nothing trades in that asset, its clock stops. The market clock we’d discussed so early on now had a very specific job.

Changing one sentence in the assumptions was easy. Redoing everything that followed from the new equation was a considerable undertaking. Given my own mathematical skills, starting over on my own would have been unrealistic. Even the model I was using then could take on that work. Once we’d redone the derivations, the main conclusions I cared about still held.

That experience stayed with me. The same physical intuition that had suggested the coordinates had also made me comfortable with a recovery mechanism that fell apart as soon as I questioned it. How could I have known in advance which part of the intuition was sound? I couldn’t. We had to follow it far enough to get something we could test.

## I started looking for problems to try the tool on

I’d set out to learn whether the market could crash. Once I saw how much variety such a simple representation could capture, I began to suspect we knew very little about the tool itself.

I wanted a theorem with a notoriously difficult proof and a known answer. How much simpler could we make the proof by changing coordinates? The model first suggested looking in an existing order-book model. That struck me as too close to home. Our two integrals already corresponded to cumulative depth and execution cost there. How much would another successful calculation in the same setting tell us?

We kept [derivations for three classical problems in Paper I][5]. One involved option hedging. A hedger adjusts a position in response to the stock price, and the adjustment itself moves that price. As we took this problem further, Astra came up with a price difference that caught my attention.

For a one-year at-the-money call, we set the stock price and strike at 100 and external volatility at 20%. The ordinary Black-Scholes model gave us 7.96557. Our model gave us 10.44210. I asked why they were so far apart.

Astra calculated a third price, **8.29210**.

We’d adjusted the payoff at expiry to meet the hedging conditions, and we’d also allowed the hedge to move the stock price. The middle figure kept the adjusted payoff while letting the stock price follow ordinary Black-Scholes dynamics. Now we could change one thing at a time. The first step added about 0.33. The second added about 2.15. In that order of comparison, under [these assumptions of strong price impact][6], hedging feedback accounted for 86.82% of the gap. Astra checked the result again by [direct integration][7].

If I said that I asked the questions and the AI did the derivations, you’d miss the most interesting step. All I’d asked was what explained the gap. Astra designed the control.

## Once it got easier to redo the mathematics

In the lab I used to change the substrate, the catalyst, the solvent or the temperature. Now I change a market rule, try a different representation or hold something fixed that we’d previously allowed to vary. Then I ask the model to work through the consequences. When the results come back, sometimes we discuss where the calculation went wrong. Sometimes we wonder whether we asked the wrong question to begin with.

**For me, research that relies primarily on logical deduction has come to feel very much like an experimental science.**

The biggest change is what I’m willing to try. One assumption looks a little dubious. Changing it would mean redoing dozens of pages of mathematics. In the past, I might never have been able to make that comparison. Now I can ask the model to work it out again, lay the two sets of results side by side and see which conclusions changed with the assumption and which ones survived.

Of course, if the model works through a problem ten times and agrees with me every time, that still doesn’t constitute a proof. In an early draft of [Paper III][10], we thought that once each buyer’s purchase limit was fixed, the opening quantity determined the final volume. During review we realized that an incumbent could hit a limit just as a new buyer entered, leaving another buyer room to purchase more at that same price. We constructed a [four-buyer counterexample][11]. With the opening and all limits fixed, varying a single later purchase gave different final volumes. [Getting a few numbers out of the calculation][14] was just the beginning. We still had to prove that the trades were feasible and that no buyer could gain by changing course unilaterally.

If a model can take on much of the work of derivation and proof, where should a researcher put the most thought? I now care most about two questions. Is the problem worth asking? And what grounds do I have for thinking this particular method can solve it?

Recently, for instance, I’ve been rethinking the structure of the first two papers. I’d like to find a theorem simple enough to motivate directly from an intuition about the market, yet powerful enough to yield a whole series of results. There’s a trap here. Tell the model what conclusion you want and it can keep adding lemmas and conditions wherever the argument won’t quite go through. Eventually you have a proof. The reader still has no idea what anyone saw in the market that made them suspect such a mathematical structure was there in the first place.

That first glimpse is what I’m after. A single trade changes both cash and inventory. Could the two paths they trace be different projections of the same geometric object? If that conjecture is useful, it should help us see familiar results afresh. Better still, it might lead us to questions we hadn’t thought to ask. We’re exploring that possibility now.

Models can suggest conjectures like this, too. But I wouldn’t judge the quality of a question by counting how many times a model praised me for asking it. There’s a subtler problem than outright flattery. The model spots a small problem along the way and digs deeper and deeper. Every step yields something. Meanwhile, it’s been a long time since we made any progress on the question I cared about.

And I have a lazy streak. The better the model gets, the more tempted I am to hand it the next step. Almost without noticing, I might hand over the decision about whether that step is worth taking.

So here’s a question I think could tell me when we’ve wandered off course. If we solved this little problem completely tomorrow, how much would it change my understanding of the original question?

## Why write this memo?

At the end of the interview, ChatGPT asked me how I thought a human and an AI should be ordered on a byline.

Frankly, I’ve always disliked the way academia uses author order to rank people. Take the market clock. I suggested the physical analogy. I was also the one who began to doubt it. The model did most of the work of turning scattered ideas into equations and redoing the derivations when the assumptions changed. Which step mattered most? Which one could we have skipped and still got the results we have today? I can’t put a score on each contribution, and I don’t see how doing so would help anyone understand the research.

Once jobs, grants and reputations depend on those scores, though, people have every reason to fight over them.

The situation today is particularly awkward. Suppose a journal won’t accept an AI as an author. Only human names can appear on the byline. When readers see a paper with one name on it, how can they tell who did most of the work? If I can keep quiet about the collaboration and claim all the benefits for myself, silence may well be the most rational way to advance my own interests in a competitive profession. I find that pretty sad.

I’ve left academia, and I have no plans to submit these working papers to journals. That gives me some room to do as I see fit. [Paper I carries my name alone][15] and states at the end that Astra led the mathematical work. On Papers II through V, I put GPT-6.3 Astra first and made myself corresponding author. I chose the problems, helped develop the method, read every paper in full, checked the conclusions and went through revision after revision. I think I’ve earned the corresponding author role. I take responsibility for the claims, proofs, computations, references and any corrections. [Independent review remains open.][16]

Even that arrangement leaves a lot out. From the title pages alone, you’d never know that an earlier model was the one I first discussed price, volume and the market clock with. You couldn’t tell who first suspected something was wrong with the recovery assumption, or who worked through the revised equations.

If I’m going to leave one more document alongside the papers, I’d like it to read like a lab notebook. I want someone coming to this work later to see what we were trying to find out, why we took the route we did, where we nearly went wrong and what made us change our minds.

Above all, I want to preserve the question we once stopped to ask.

**If everyone has stopped trading, who’s still moving the price?**

---

## Contributions

### This memo

**Siyuan Ye** recounted his research experience and discussed problem selection, mathematical intuition, research methods and authorship. During the interview, he corrected assumptions about his initial motivation and the identity of the model involved in the early work.

**ChatGPT** conducted the voice interview and asked follow-up questions. **Codex** drew on the interview, earlier research conversations and the manuscripts to organize the account, select examples, check figures and sources, draft the first-person narrative and translate it into English. “I” refers to Siyuan Ye. The wording, organization and some interpretive connections were supplied by Codex.

### The research discussed here

**Siyuan Ye** proposed measuring price changes by the shares and cash required to produce them. He chose the problems, proposed and revised assumptions about market mechanisms, reviewed the manuscripts, checked the conclusions and decided which directions to pursue. He takes responsibility for the claims, proofs, computations, references and corrections in all five working papers.

Ye recalls that **GPT-6.2** participated in the early discussions of price and volume, generalized coordinates and the market clock, translated fragmentary intuitions into equations and reworked the derivations after the recovery mechanism changed. **GPT-6.3 Astra** led much of the subsequent mathematical development, proof construction, numerical verification and drafting in the GPC project. It also helped formulate hypotheses and design controlled comparisons. The [contribution statements for the five papers][15] describe the work on each manuscript.

**Gemini** reviewed the English drafts and raised mathematical objections. **Codex** integrated revisions, checked objections against the original proofs, ran numerical checks and inspected the finished manuscripts.

[1]: https://siyuan-chat.github.io/generalized-price-coordinates/site/read-I.html#page-10
[3]: https://github.com/Siyuan-chat/market-crash-reachability/blob/41c039e9c44f0c22ef3b018a0980226256784241/paper/paper.tex#L233-L238
[4]: https://github.com/Siyuan-chat/market-crash-reachability/blob/41c039e9c44f0c22ef3b018a0980226256784241/paper/paper.tex#L966-L970
[2]: https://github.com/Siyuan-chat/market-crash-reachability/blob/41c039e9c44f0c22ef3b018a0980226256784241/paper/paper.tex#L123-L140
[5]: https://siyuan-chat.github.io/generalized-price-coordinates/site/read-I.html#page-12
[6]: https://siyuan-chat.github.io/generalized-price-coordinates/site/read-I.html#page-31
[7]: https://github.com/Siyuan-chat/generalized-price-coordinates/blob/056666c19ec92264f504b9d18705967cfa309616/checks/I/run.py#L289-L304
[10]: https://siyuan-chat.github.io/generalized-price-coordinates/site/read-III.html#page-1
[11]: https://siyuan-chat.github.io/generalized-price-coordinates/site/read-III.html#page-52
[14]: https://github.com/Siyuan-chat/generalized-price-coordinates/blob/056666c19ec92264f504b9d18705967cfa309616/checks/III/check_entry_blocks.py
[15]: CONTRIBUTIONS.md
[16]: STATUS.md

### Continue reading

[GPC I](https://siyuan-chat.github.io/generalized-price-coordinates/site/read-I.html) · [GPC III · Four buyers](https://siyuan-chat.github.io/generalized-price-coordinates/site/read-III.html#page-52) · [Authorship and contributions by paper](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/main/docs/CONTRIBUTIONS.md) · [Research home](https://siyuan-chat.github.io/generalized-price-coordinates/site/index.html)

### LaTeX sources at the time of the interview

[GPC I · p. 10](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/056666c19ec92264f504b9d18705967cfa309616/papers/I/paper.tex#L1028-L1035) · [GPC I · p. 12](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/056666c19ec92264f504b9d18705967cfa309616/papers/I/paper.tex#L426-L434) · [GPC I · p. 31](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/056666c19ec92264f504b9d18705967cfa309616/papers/I/paper.tex#L2594-L2635) · [GPC III · p. 1](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/056666c19ec92264f504b9d18705967cfa309616/papers/III/paper.tex#L535-L552) · [GPC III · p. 52](https://github.com/Siyuan-chat/generalized-price-coordinates/blob/056666c19ec92264f504b9d18705967cfa309616/papers/III/paper.tex#L3696-L3750)
