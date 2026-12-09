---
layout: post
title: "from chrome to brave: costs and benefits"
date: 2026-12-09
lang: en
ref: chrome-to-brave
description: "from chrome to brave: costs and benefits"
article: true
categories: [browser, privacy]
---

chrome and brave share the same engine [chromium], so the question is not which one renders a page faster. the real question is what changes in everyday use when you move from one to the other, and what you give up in the process.

## what you gain

the main difference is the defaults. brave blocks ads and trackers without installing anything, thanks to shields [a feature built into the browser, not an extension]. chrome leaves that job to extensions.

and this is where the biggest point lies. google is moving forward with manifest v3, chrome's new extension model, which limits the blocking capabilities of tools like ublock origin. raymond hill, the developer of ublock origin, has estimated that blocking effectiveness drops by roughly 30-40% under those constraints. shields, being part of the browser, does not depend on manifest v3 and is not affected by it.

on performance, let's be honest. brave claims lower cpu and ram usage and faster page loads than chrome, but those are numbers published by brave itself, on a single operating system, and the same study finds no significant difference in javascript benchmarks. the real part of the advantage is that by blocking scripts and trackers, the browser simply has less to load.

## what you lose, or accept

switching to brave is not free, even if it costs no money.

- integration with the google account is less immediate [sync, profiles, passwords]. brave has its own sync, but it is a separate system.
- brave ships features many people do not want: a crypto wallet, bat [basic attention token] and ai tools. they can be turned off, but they are there.
- the company's history has a few shadows. in 2020 it emerged that brave was adding an affiliate code to the urls of some cryptocurrency sites typed by users. the company fixed the behavior, but it remains a precedent.
- the business model still depends on advertising and on its own token, so it is not a choice free of interests.
- a few sites may break with shields on. turning it off for that site is enough, but it is a friction that chrome does not have.

## the real cost of switching

in practice the cost is low. brave is built on chromium, so extensions from the chrome web store install without trouble, and importing bookmarks, history and passwords takes a few minutes. the real cost is some time spent on settings and giving up a few conveniences of the google ecosystem.

## the balance

for anyone who wants less tracking and ad blocking that does not depend on google's decisions, the cost/benefit ratio is favorable: little changes and a lot is gained in default privacy. for someone who lives inside google services and uses the browser mostly for those, the advantage is subtler and the switch makes less sense.

and if brave's extra features do not convince you, other paths exist [firefox, or a chromium browser without crypto], but that is another discussion.