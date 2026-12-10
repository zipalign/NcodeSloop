---
layout: post
title: "how to back up whatsapp to the cloud without a google account"
date: 2025-09-16
lang: en
ref: wa-backup
description: "how to back up whatsapp to the cloud without a google account"
article: true
categories: [howto, android, whatsapp]
---

## the deep roots of my whatsapp chat archive

it was 2010 when I bought my first android phone. it cost 199€, and I could afford it thanks to the company reimbursement my first real job contract entitled me to.

it was a [sony ericsson X8](https://www.gsmarena.com/sony_ericsson_xperia_x8-3403.php){:target="_blank"}. a phone that's 15 years old today, but looking at it now you'd swear it was at least twice that, considering how far technology has come since 2010.

thanks to what a future-proof operating system like android had to offer, I managed to leave behind sms and the frustration of being able to send photos only through outrageously expensive mms, because I could finally join in on that technological marvel called whatsapp. it was a small revolution: pictures, voice notes, videos, words, all included in the internet traffic I was already paying my provider for.

during my first jumps from one firmware to another on that phone [because I've always been a bit too much of a nerd, and I've always found the limits that go by the name of *default* far too tight] I ended up losing my earliest message archives and whatsapp chats.
but once I'd learned my lesson, I managed, more or less, to keep a fairly continuous archive of my chats, at least from 2012 onward.

that archive has survived a dozen phone changes and a three-digit number of firmware flashes [for a while even on a weekly basis, in the good old days of Xiaomi's orange fridays].
as of today, after 13 years, [this archive]({{ '/assets/files/wa-backup/wa-size.jpg' | relative_url }}){: .image-popup } weighs in at around 18GB.

## when the backup started costing money

a few years ago whatsapp finally rolled out a rather handy feature: syncing chat backups with a google account, so you'd always have an up-to-date copy in the cloud, on your gdrive space. that way, whatever might happen to the phone [theft, spontaneous combustion, a fried motherboard, kernel panic] your chats wouldn't exist only locally, but would also be safe on big G's cloud.
great, a safety layer so that, along with the phone, I wouldn't lose the chats stored inside whatsapp either.

a couple of years ago, though, Google made a thoroughly profitable business decision [for itself]: it announced that the space taken up by whatsapp backups would count toward the total storage available on gdrive.
google accounts on the free plan get a maximum of 15GB in total [emails, photos, files and so on].

ça va sans dire that for me this meant losing that safety layer I just mentioned. I could no longer save my backups on gdrive and I'd be forced to keep them only locally, with all the risks that come with that.

so I decided to procrastinate, and for a few months I renewed my google one subscription every 30 days, which cost 2€/mo and gave me 100GB on gdrive. more than enough to fit everything: emails, photos, all the rest and even the whatsapp chat backup.
then a year ago I decided to procrastinate even more, and signed up for a yearly google one plan at 20€/y.

this coming weekend, though, that subscription was going to expire, and I'd have to renew it. for another year, or at least another month.

## breaking free from google

but for some time I'd already taken the right precautions. thanks to [a wonderful app](https://metactrl.com/#our-apps){:target="_blank"} [a must-have I can't do without anymore, maybe the most important app I've ever installed on my mobile devices], I'd already synced my local whatsapp backup to a cloud hosting service of my choice.

so this morning I took one more step toward breaking free from google and from the stranglehold of paying subscriptions: I canceled my google one subscription.
this way I can keep the last 13 years of my whatsapp messages safe, and avoid paying google for a subscription that, frankly, I was fed up with having to keep shouldering.

not to mention that I'm slowly trying to wean myself off google services.
I'm well aware it's an almost impossible mission, since the vast majority of the services I use daily for practically everything come from big G or from an american company like meta or microsoft, but I want to try, at least, to loosen that dependence as much as I can.

I've always dismissed as overly paranoid those who spoke up for online privacy rights and for the conscious use of technology. to enjoy quality services for free, it's implied that the price to pay is the trading of your data and profiling. but I think we've reached a point in history where this kind of topic deserves a fresh, updated look, and [what awaits us](https://fightchatcontrol.eu/){:target="_blank"} in a future I hope is as far off as possible is not reassuring at all.

## syncing the backup to a cloud of your choice

but let's see in detail how to sync the whatsapp backup to a cloud hosting service of our choice.

unlike other apps such as swift backup, metaCTRL's autosync app can access the /Android directory in the user storage /sdcard, and that's a crucial step.
whatsapp backups [along with everything else, like images, documents, voice notes, stickers, etc..] are saved in there, and we need to be able to reach them in order to move it all to the cloud.

this is the list of cloud services natively supported by autosync:

- Google Drive
- OneDrive
- Dropbox
- Box
- MEGA
- pCloud
- Yandex.Disk
- Nextcloud
- ownCloud
- WebDAV
- LAN/SMB
- SFTP
- FTP

the last protocols in particular let you set up syncing independently of the big players at the top of the list.

once we've entered the login credentials for the service we picked, we need to reproduce on the cloud the same directory/file hierarchy found on the phone. so we create a directory on the cloud called `whatsapp_backup` and set it up so that it contains everything saved inside `/sdcard/Android/media/com.whatsapp`
this way we'll have the path `/whatsapp_backup/WhatsApp` on the cloud, holding all our files.

let's remember to set the sync in autosync to *upload mirror* [so that deletions are synced too] and, above all, let's not tick the option that excludes hidden files or subfolders.

## restoring the backup on a new phone

when we need to restore the whatsapp backup on a new phone or on a clean install of the OS, here's how to go about it:
first of all, we have to manually recreate the same structure on the phone under the `/Android` folder, making sure to end up with this path: `/Android/media/com.whatsapp/WhatsApp`. inside it there will then be the various `Backups`, `Databases`, `Media` folders, etc..

to bring the files we saved on the cloud back to that path, we can reconfigure autosync to do it automatically, but ***first*** we have to manually create the directory structure on the phone. only after that do we set autosync to download [and no longer *upload mirror*] from the cloud to the phone.
we could also move the files over MTP, by connecting the phone to a computer that already has the previously synced files stored locally, but MTP is extremely slow and clunky, especially with a large amount of files to handle.

up to this point, though, we still haven't reinstalled whatsapp on the phone.
and this is a crucial step: whatsapp must be installed only after the structure under `/Android/media/` has been created and filled with all the files and folders, otherwise the restore isn't offered at startup.

once all the files have been copied / downloaded, we can install whatsapp and launch it for the first time. we enter the phone number linked to the backup we made earlier and right after that we'll be [offered the restore]({{ '/assets/files/wa-backup/wa-restore.png' | relative_url }}){: .image-popup }.

one warning, though: if a google account with a gdrive backup is set up on the phone, whatsapp might offer us that one instead of the local backup. to force a restore from the local backup, before launching whatsapp we can temporarily remove the google account from the phone [settings > accounts], and add it back once the restore is done.

it's important to restore at this stage. if we tapped "skip", the backup wouldn't be restored, and at the next backup the existing one would be replaced by one containing only the chats received from that moment on.