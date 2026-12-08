---
layout: post
title: "TailScale as a security layer against data theft"
date: 2024-10-02 12:00:00 +0100
lang: en
ref: tailscale
description: "TailScale as a security layer against data theft"
article: true
categories:
  - tailscale
  - android
  - PC
---

tonight I learned that there's a bug in google's protection and security systems that lets an attacker access a google account simply by opening the login page with a browser that has stored the email owner's cookies.
to get those cookies it's enough to write a malware that exports the victim's data to an external server or an email address, in this case the cookies stored on the PC by the various browsers.
once the attacker has that data, all they need to do is import it onto their own machine, hit refresh [F5] in their browser and magically they'll be logged into the victim's account.

there was a time when I kept [a nerd blog](http://web.archive.org/web/20081216032134/http://www.deviantdark.altervista.org/){:target="_blank"}.
I had started using GNU/Linux machines some time before and had gotten passionate about all those debates over free software. I had turned into a jehovah's witness but with far less spiritual connotations.
and every time I achieved a success using an operating system other than windows, I'd note it down in my blog, reporting step by step everything I'd had to type in the terminal to, say, install the ATI VGA drivers on my computer. this because I often had to format the hard disk and reinstall the operating system from scratch. that way, I could simply go online and read the various guides I needed to configure my machine right there in my blog.
and the interesting thing was that there were even people following me and commenting on my posts.
not that many, truth be told, but still more than ever interacted with me later with the arrival of social networks. but that's another story..
anyway, today I discovered this google thing, and in a regurgitation of times long past, I felt like writing here also the solution to this kind of flaw which, despite having been exposed for 6 years now, still hasn't been patched by google.
before discovering this thing tonight, this morning I tried my hand at installing and configuring a private VPN.
the software is called tailscale, and you can find various guides and videos online for configuring it on the various operating systems.
basically, a device connected to the home network will act as a gateway for the traffic bounced off the other devices that connect, precisely, to the gateway which filters all their data.
by installing tailscale on the device that will act as gateway, you'll set the exit node role on it and all the other devices [PC, tablet, smartphone, iphone, Mac] that install tailscale will configure the traffic sent from their device and route it toward the exit node, which will be the only one communicating with the provider's network.
this way any attacker wanting to infect with malware the device connected to the provider's network would end up with invalid cookies, or anyway cookies on which the victim never logged into their own account.
on that note, since I use an old android smartphone as gateway and exit node, once I logged into the play store to download the tailscale app, I finally went ahead and removed the google account configured on the android phone.
because you can never be too careful.