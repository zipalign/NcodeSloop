---
layout: post
title: "from google chrome to brave: costs and benefits"
date: 2026-12-09
lang: en
ref: chrome-to-brave
description: "from google chrome to brave: costs and benefits"
article: true
categories: [browser, privacy]
---

## google chrome über alles

google chrome is hands down the ~~new internet explorer~~ most used web browser in the world [around 70%, according to the [latest estimates]({{ '/assets/files/chrome-brave/browser_rank.pdf' | relative_url }}){:target="_blank" rel="noopener"}], while brave sits at under one percent. both are built on chromium, which means they share the same rendering engine [blink, which started out in 2013 as a fork of webcore, the heart of webkit] and the same javascript engine [v8]. so the real difference between them isn't site compatibility, and it isn't any meaningful gap in performance either. it comes down to the tools you get: privacy protection on one side, the ecosystem and tight integration with google services on the other [as long as you're okay with being tracked and profiled]. but what actually changes in everyday life when you make the switch, and what do you give up along the way?

## what you gain

the main difference is the default settings. brave blocks ads and trackers without you having to install anything, thanks to shields [a feature built into the browser, not an extension]. chrome, on the other hand, leaves that job to extensions.
and this is where the biggest point lies. google is pushing ahead with manifest v3, chrome's new extension model, which limits the blocking capabilities of tools like ublock origin. Raymond Hill, the developer of ublock origin, has estimated that blocking effectiveness drops by roughly 30-40% under those constraints. shields, being part of the browser, doesn't depend on manifest v3 and isn't affected by it.
manifest v3 [mv3] is the format in which chrome extensions are written and controlled by the browser. it doesn't just change a few permissions: it changes the architecture:
- in mv2 an extension could intercept every network request with `webRequest` in blocking mode, and decide with its own code whether to let it through.
- in mv3 that mode is no longer available to regular extensions. in its place there is `declarativeNetRequest`: the extension hands chrome a list of rules [for example "block this domain"] and the browser applies them on its own.
- persistent background pages become service workers, which chrome can suspend when they aren't needed.

google presents all of this as a gain in privacy and performance, and that's factually true.. but only in part: rules evaluated by the browser are faster and don't require host permissions, but the cost is flexibility. declarative rules come with caps on the number of rules, and ublock origin lite, the mv3 version, doesn't accept custom filter lists and can't update its filters independently of the extension.

for brave the situation is different: shields isn't an extension, so it doesn't depend on mv2 or mv3. on top of that, brave hosts a few mv2 extensions on its own servers, the full ublock origin included, which can be installed from `brave://settings/extensions/v2`. that's brave's choice and not an obligation, so whether to use them or not is left in the user's hands.

## the advantages of the ecosystem and the conscious choice over how your data is used

switching to brave isn't free, even if it costs no money.

- integration with the google account is less immediate [sync, profiles, passwords]. brave has its own sync, but it's a separate system [and, to be honest, even though it works, it doesn't come close to how seamless google chrome is]
- brave ships features that many people don't want: a crypto wallet, bat [basic attention token] and ai tools. they're the first things i turn off as soon as i install the browser, but it's still a nuisance
- the company's history has a few shadows: in 2020 it emerged that brave was adding an affiliate code to the URLs of some cryptocurrency sites typed in by users. the company fixed the behavior, but it remains a rather controversial precedent
- the business model still depends on advertising and on its own token, so it's not a choice free of interests or completely ethical
- a few sites may break with shields on. turning it off for that site is enough, but it's a friction that using chrome sidesteps without any interaction at all [a bit like sites optimized for internet explorer 6 a few decades ago]

## the real cost of switching

in practice the cost is low: brave is built on chromium [blink], so extensions from the chrome web store install without trouble, and importing bookmarks, history and passwords takes a few minutes. the real cost is some time spent on settings and giving up a few conveniences of the google ecosystem.
for anyone who wants less tracking and ad blocking that doesn't depend on google's decisions, the cost/benefit ratio is favorable: little changes and a lot is gained in default privacy. for someone who lives inside google services and uses the browser mostly for those, using brave instead of chrome is an obviously counterintuitive choice.

## side note

I still remember the early days when chrome landed on android, just after the old android market had become the google play store. typing "chrome" into the search bar to install the browser, the first result suggested was the ebook of *Burning Chrome*, William Gibson's collection of cyberpunk sci-fi short stories.