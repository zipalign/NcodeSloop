---
layout: post
title: "tailscale, a private vpn and session cookie theft"
date: 2024-06-02
lang: en
ref: tailscale
description: "tailscale, a private vpn and session cookie theft"
article: true
categories: [tailscale, android, PC]
---

## a structural flaw in google accounts

tonight I learned something unsettling: google's cookie-based session mechanism has a built-in security weakness. an attacker can walk straight into your google account just by loading your session cookies into their browser. no password, no two-step verification, nothing.

of course, to get those cookies the victim has to be infected already. all it takes is a piece of malware built to ship the victim's data off to an external server or an email address: in this case data are the cookies the various browsers store on the PC.

once the attacker has them, the rest is almost embarrassingly simple: import them on their own machine, hit refresh [F5], and like magic they're logged into the victim's account. the technique is called session hijacking. some malware goes a step further and abuses an undocumented google endpoint, multilogin, to bring expired cookies back to life, which means the attacker can keep their access even after you change your password.

## nostalgia trip

there was a time when I ran [a nerdy blog](http://web.archive.org/web/20081216032134/http://www.deviantdark.altervista.org/){:target="_blank"}.
I had recently switched to GNU/Linux back then, and gotten completely sucked into all those endless debates about free software. I'd basically become a jehovah's witness, just with a lot less spirituality.

every time I got something working on an operating system that wasn't windows, I'd write it up on my blog, step by step, down to every command I'd typed in the terminal to, say, get the drivers for my VGA ATI card running. I did it because I was constantly wiping the hard drive and reinstalling everything from scratch. that way I could just get online and follow my own guides to set the machine up again.

and the funny thing is that people actually followed me and commented on my posts.
not a crowd, truth be told, but still more than I ever heard from anyone once social networks showed up. but that's a story for another day..

anyway, I found all this out today, and in a rush of nostalgia for those days I felt like writing down what can be done about this kind of flaw, and what can't. it was discovered in october 2023 and went public in december of the same year. google says it secured the accounts that were compromised, and this april it announced a protection that ties a session to the device it started on, but that's still experimental, so the root of the problem is still there.

## what tailscale doesn't do

earlier this morning, before stumbling on all this, I set up a private VPN.
it's called [tailscale](https://tailscale.com/){:target="_blank"}, and there are plenty of guides and videos online for every operating system.

the idea is simple: a device on your home network can act as an exit node. the other devices [PC, tablet, smartphone, iphone, Mac] with tailscale installed can choose to send their internet traffic through it, and the exit node is the only one that actually talks to your provider's network. it's not automatic, though: every device has to opt in.

at first I figured this might protect me from cookie theft too, but a minute of thinking was enough to see that it doesn't. the malware isn't sniffing cookies off the network. it reads them straight out of the browser on the infected PC and sends them to its own server. the exit node is no barrier, and the stolen cookies stay perfectly valid, because they come from the real session.

tailscale is still handy for other things: encrypting my traffic on networks I don't trust, and reaching my devices at home from anywhere. but against this particular attack, it does nothing.

## what really helps

- keeping the PC clean, because that's where the cookies get stolen
- if I suspect an infection, going to the devices page of my google account and signing out or revoking the sessions: according to google, a revoked session can't be revived with stolen cookies
- changing the password, knowing that on its own it won't be enough if the cookie has already been regenerated

speaking of which, since I use an old android phone as both gateway and exit node, once I'd logged into the play store to download the tailscale app, I removed the google account from the phone. it doesn't protect my other devices, but a phone that's always on and always connected is a juicy target, and this way there's less to steal if it ever gets infected.
because you can never be too careful.