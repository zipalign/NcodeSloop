---
layout: post
title: "morphe-manager: rethinking the patching system on android"
date: 2026-12-07 12:00:00 +0100
lang: en
ref: morphe-manager
description: "morphe-manager: rethinking the patching system on android"
article: true
categories: [android, sideloading]
---

## from ReVanced to Morphe
there was a period in the android world when releases of *patched* apps was thriving, especially those related to the most popular streaming services such as spotify and youtube. the most active development team in that space went by the name of *vanced*, later renamed *re-vanced*.
they had become so popular that even *bait* web pages with names similar to the original one had been created, publishing patched apps of dubious content themselves [.apk files that mostly did work, but probably contained malicious code inside].
I always followed the events involving the team from a relatively safe distance. I only used their youtube app to avoid ad breaks, playback interruptions when the app was not in the foreground, and other wonderful annoyances resulting from the fact that I did not want to excessively fatten the mountain view company, which tries in every way to wear users down just to squeeze a few cents out of them for the premium subscription [*do you want to know how much your car is worth?* has now become a [meme]({{ '/assets/files/morphe-manager/meme.png' | relative_url }}){: .image-popup } on italian reddit].
I do not know in detail what happened inside the revanced team, but in conjunction with the declaration of war launched by spotify against their patched app for skipping ads [just to identify a time frame, the two events could very well be unrelated and have no correlation], the development of apps by the team under the revanced name ceased to exist.
some of the most active developers rebuilt a new project from scratch, along with a patching system completely different from what existed with revanced.
that is how [morphe](https://morphe.software/){:target="_blank"} was born.

## what is morphe-manager
unlike individual *modded* .apk files designed to work directly after installation, morphe has a control center called morphe-manager.
patches that allow modifying 3 applications are already included in its internal database by default: reddit, youtube and youtube music.
thanks to these patches, it is possible to use the official .apk file of the application as a base, and then apply modifications aimed at improving its use. in the specific case of youtube, for example, you can get an endless number of customizations: from background playback to ads removal; from feed contents customization to other aesthetic changes.
since youtube is a google product, the vast majority of users use it with their account to save playlists, channels, etc..
morphe offers the possibility of logging into the app through [microG RE](https://github.com/MorpheApp/MicroG-RE){:target="_blank"}, another fundamental application in the process of mitigating tracking and data collection by google. it is enough to sign in to microG with your google credentials, and you can enjoy a much cleaner youtube experience, free from distractions or useless things.
but this is only the tip of the iceberg.
thanks to the contribution of independent developers or enthusiasts, it is possible to import other patch sources into morphe-manager, in order to expand the support database. and the vast majority of these sources are published on github, with open and inspectable code, so that the presence of any malicious scripts can be identified early and the risk threshold can be lowered considerably.
a [web page](https://morphe-patches.software/#apps:new){:target="_blank"} has been made available with the list of available patches, divided by individual app.

## the new frontier in mitigating data collection by GAFAM
the extremely interesting thing for me, though, is this: I have been trying for some time to replace the use of some data-hungry apps with more ethical counterparts, or at least ones that do not constantly profile me.
however, there are apps that, despite having fairly valid alternatives, force me to make compromises that undermine their use and/or the user experience [commonly called UX/UI]. one of these is undoubtedly navigation through google maps.
but fortunately the developer bearinmind came to my rescue, whose patches allowed me to mitigate [and not by a little] the collection of my data on such an important and *sensitive* application as google maps.
[here]({{ '/assets/files/morphe-manager/gmaps-patches.png' | relative_url }}){: .image-popup } is the list of functions that their patches allowed me to apply.

these patches allow me to use google maps without signing in to my google account [it would still be possible through microG, though], and the collection of data about my movements, the places I visit and the times I am at home is significantly reduced with these.
however there still was a major problem: the app [not having been installed through official channels] did not appear in the list of apps compatible with android auto, making in-car navigation take a leap back in time of about ten years, when we still had to rely on the phone display to get directions.
but fortunately, even in this case, there is a [patch source]({{ '/assets/files/morphe-manager/aa-patches.png' | relative_url }}){: .image-popup } that solves this problem.

to apply these very patches, however, it is mandatory to have **root permissions** on your device to access system directories. the installation of the modified android auto .apk cannot happen without them, since AA is a system app.
by proceeding with the installation through root-mount, though, the patches can be successfully applied and android auto finally recognizes the modified app, making it appear in the [android auto launcher]({{ '/assets/files/morphe-manager/aa-launcher.png' | relative_url }}){: .image-popup }.
you can tell that it is the *ungoogled* app because the icon has light blue tones instead of those of the original app.

## uncertainty about the future
with the beginning of the new year, AD 2027, google will introduce a significant tightening of app sideloading [installation outside official channels]. these changes will obviously affect all google certified devices, therefore almost all android phones in circulation. the only ones that will not be impacted by this tightening will be devices with a *vanilla* android OS or an AOSP-based one, such as grapheneOS or lineageOS.
at first it will not be a big deal: you will just have to go into [developer options]({{ '/assets/files/morphe-manager/2027_1.jpeg' | relative_url }}){: .image-popup }, enable the sideloading [flag]({{ '/assets/files/morphe-manager/2027_2.jpeg' | relative_url }}){: .image-popup } [specifying that we are not operating under the dictation of someone who is trying to [scam us]({{ '/assets/files/morphe-manager/2027_3.jpeg' | relative_url }}){: .image-popup }] and wait for [24 hours]({{ '/assets/files/morphe-manager/2027_4.jpeg' | relative_url }}){: .image-popup } after the device restart. once that cooling-down period has passed, everything will go back to how it was before.
but the point is another one, and it raises major concerns: this is only the first step towards an arbitrary restriction of users’ use of their own hardware. nothing can get it out of my head that, sooner or later [more likely sooner than later], google will extend this restriction and remove the 24-hour cooldown period, making sideloading on android de facto impossible.