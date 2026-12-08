---
layout: post
title: "create a cloud whatsapp backup without a google account"
date: 2025-09-16 12:00:00 +0100
lang: en
ref: wa-backup
description: "create a cloud whatsapp backup without a google account"
article: true
categories:
  - howto
  - whatsapp
---

it was 2010 when I bought my first android phone. it cost €199 and I bought it thanks to the company reimbursement that my first serious work contract allowed me to benefit from.
it was a [sony ericsson X8](https://www.gsmarena.com/sony_ericsson_xperia_x8-3403.php){:target="_blank"}. a phone that is now 15 years old, but looking at it now it seems at least twice as old, so much has technology developed since 2010.
thanks to the potential offered by an operating system as future-proof as android, I managed to leave behind sms and the frustration of only being able to send photos through expensive mms, because I could finally use that technological marvel called whatsapp too. it was a small revolution: images, voice messages, videos, words, everything included in the internet traffic I was already paying my provider for.
during the first firmware changes on my phone [because I have always been excessively nerdy, and I have always found the limitations that go by the name of *default* too restrictive], I was forced to lose my first archives of whatsapp messages and chats.
but once I had learned the lesson, I managed to keep a fairly linear archive of my chats, at least from 2012 onwards.
this archive has survived about a dozen phone changes and a three-digit number of firmware changes [for a while even on a weekly basis, in the good old days of Xiaomi orange fridays].
to this day, after 13 years, [this archive]({{ '/assets/files/wa-backup/wa-size.jpg' | relative_url }}){: .image-popup } amounts to about 18GB.

a few years ago, whatsapp finally implemented a rather practical feature: syncing chat backups with a google account, so as to have an always up-to-date cloud copy on gdrive space. this way, whatever might happen to the phone [theft, spontaneous combustion, fried motherboard, kernel panic], the chats would not be saved only locally, but also safely on big G's cloud.
great, a security layer that would ensure that, in addition to the phone, the chats archived inside whatsapp would not be lost either.
a couple of years ago, however, Google made a commercially very profitable choice [for itself]: it announced that the space taken up by whatsapp backups would be counted towards the total available space on gdrive.
google accounts on a free plan have a maximum total space of 15GB [including email, photos, files, etc.].
ça va sans-dire that, for me, it would have meant losing the security layer mentioned above. I would no longer have been able to save my backups on gdrive and I would have been forced to keep them only locally, with all the associated risks.
I therefore decided to procrastinate, and for a few months I renewed my google one subscription every 30 days, which cost €2/month and gave me 100GB of gdrive space. more than enough to fit everything in: email, photos, everything else and also the whatsapp chat backup.
then, a year ago, I decided to procrastinate even more and subscribed to an annual google one plan for €20/year.
however, next weekend this subscription would have expired, and I would have had to renew it. for another year, or at least for another month.
but I had already taken the right precautions some time ago. thanks to [a wonderful app](https://metactrl.com/#our-apps){:target="_blank"} [a must-have I can no longer do without, perhaps the most important app I have ever installed on my devices], I have already synced my local whatsapp backup with a cloud hosting service of my choice.
so this morning I took another step forward in my emancipation from google and from the grip of subscription payments: I deactivated my google one subscription.
this way I can safely keep my last 13 years of whatsapp messages and avoid paying for a subscription that, objectively, I found tremendously annoying to keep having to bear.
not to mention that I am slowly trying to emancipate myself from google services.
I am well aware that this is an almost impossible mission, since the vast majority of the services I use every day for practically everything are provided by big G or by a US-made company such as meta or microsoft, but at least I want to try to smooth out this dependency as much as possible.
I have always dismissed those who spoke out for online privacy rights and the conscious use of technological tools as excessively paranoid. in order to use quality services for free, it is implicit that the price to pay is the buying and selling of data and profiling. but I believe we have reached a point in history where these kinds of issues need to be analysed from a new and updated perspective, and [what awaits us](https://fightchatcontrol.eu/){:target="_blank"} in a future that I hope will be as distant as possible is not reassuring at all.

but let's look in detail at how to sync the whatsapp backup with a cloud hosting service of our choice.
the autosync app by metaCTRL, unlike other apps such as swift backup, allows access to the /Android directory present in the /sdcard user storage, and this is a fundamental step.
whatsapp backups [including all the other files such as images, documents, voice notes, stickers, etc..] are saved there, and it is necessary to be able to access them in order to transfer everything to the cloud.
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

above all, the last protocols allow the synchronisation to be set up independently of the big players, which are instead at the beginning of the list.
once the access credentials for the chosen service have been set up, we need to reproduce on the cloud the same directory/file hierarchy present on the phone. so we create a directory on the cloud called `whatsapp_backup` and set it up so that it contains everything saved inside `/sdcard/Android/Media/com.whatsapp`
this way, we will have the path `/whatsapp_backup/WhatsApp` on the cloud, which contains our files.
let's remember to set up the synchronisation through autosync as *upload mirror* [so that deletions are synced as well] and, above all, let's not tick the option to exclude hidden files or subfolders.

when we need to restore the whatsapp backup on a new phone or on a clean installation of the OS, we will need to proceed as follows:
first of all, we need to manually recreate the same structure under the `/Android` folder on the phone, making sure to have this path: `/Android/Media/com.whatsapp/WhatsApp`. inside it there will then be the various folders `Backups`, `Databases`, `Media`, etc..
to bring the files we saved on the cloud back to that path, we can reconfigure autosync so that it does it automatically, but ***first*** we need to manually create the directory structure on the phone. only afterwards should we set autosync to download [and no longer *upload mirror*] from the cloud to the phone.
we could also bring the files back via MTP, by connecting the phone to a computer that already has the previously synced files locally, but the MTP protocol is extremely slow and cumbersome, especially with a significant number of files to manage.
up to this point, however, we have not yet reinstalled whatsapp on the phone for the backup restore.
and this is a fundamental step: whatsapp must be installed on the phone only after the structure under `/Android/Media/` has been created and filled with all the files and folders, otherwise the restore is not offered during startup.
once the copying / downloading of all the files is finished, we can install whatsapp and start it for the first time. we enter the phone number associated with the backup made previously, and immediately afterwards we will be [offered to restore]({{ '/assets/files/wa-backup/wa-restore.png' | relative_url }}){: .image-popup }.

it is extremely important to restore at this stage. if we clicked on "skip", the backup would not be restored and the one present locally could be irreversibly corrupted.