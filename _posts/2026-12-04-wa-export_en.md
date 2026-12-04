---
layout: post
title: "create a navigable web page from your whatsapp chats"
date: 2026-12-04 12:00:00 +0100
lang: en
ref: wa-export
description: "create a navigable web page from your whatsapp chats"
article: true
categories:
  - howto
  - whatsapp
---

in my slow but steady journey of disconnecting and emancipating myself from big tech, i found and refined a system suited to my specific case for exporting chats with my whatsapp contacts.

inside there are 15 years of life, and they have always been at extreme risk during every firmware and phone change i have made over time. i have however managed to preserve everything, at least for 90%, and now i want to archive the most important chats in a way that i am not always tied to using that messaging platform to search for old conversations.

the fundamental requirement to proceed is having obtained root permissions on your phone. without them, the export would require an additional archive decoding step. i tried, but personally i did not succeed. most likely i made a mistake in the decryption script, but rather than waste time debugging, i preferred to take the easy route, since from the very day i bought my phone i unlocked the bootloader and obtained root privileges with magisk.

you therefore need to extract these 2 files from the phone:

- <span class="inline-path">msgstore.db</span>
- <span class="inline-path">wa.db</span>

both archived under <span class="inline-path">/data/data/com.whatsapp/databases</span> [directory navigable only with root permissions].

once the files have been extracted from their save path, they need to be copied to a directory on the pc.

i still use a windows 10 machine, i am obviously considering switching to a gnu/linux distro to get back those vibes i loved so much back in 2008, but it is still a work in progress project.

the two files above need to be placed in the root of a directory created for this purpose [preferably at a short path, like <span class="inline-path">X:\WA-Export</span>].

also inside that directory, you need to copy the <span class="inline-path">/Media</span> directory present at the path <span class="inline-path">Android/media/com.whatsapp/WhatsApp</span>. this directory is navigable on the phone even without root permissions, but since both in terms of size and number of files and subdirectories allocated it is a rather cumbersome folder to copy out of the phone with a simple usb cable, i found an alternative method.

using [autosync by ttxapps](https://play.google.com/store/apps/details?id=com.ttxapps.autosync){:target="_blank"}, i configured a directory on my pCloud account to automatically sync with that path. in this way the files and the original storage structure are kept intact and i also have a backup copy on the cloud.

since that same directory on pCloud can also be synced to the pc, it is much faster and more convenient to already have a copy ready on the computer to copy-paste into the export directory, like <span class="inline-path">X:\WA-Export</span>.

to sum up, i will have a directory called <span class="inline-path">WA-Export</span> containing the whatsapp <span class="inline-path">\Media</span> directory, exported from the phone, and the two <span class="inline-path">.db</span> files exported from the directory accessible only with root permissions.

now I need to copy 2 more files inside it:

- [this python script]({{ '/assets/files/WA-export/wa_single_chat_exporter.py' | relative_url }}){:target="_blank"} [you obviously need to have [python](https://www.python.org/downloads/){:target="_blank"} installed on your machine and add it to the [path]({{ '/assets/files/WA-export/PATH-python.png' | relative_url }}){:target="_blank"} in the environment variables]
- the [.json file]({{ '/assets/files/WA-export/legacy_emoji_map.json' | relative_url }}){:target="_blank"} with the emoji map

now everything is ready to start the export.

the command to run via cmd or powershell is the following:

```bash
py wa_single_chat_exporter.py --db msgstore.db --wa-db wa.db --media-root Media --phone 3333333333 --output-dir output\chat-3333333333 --title "contact name" --page-size 200
```

you obviously need to replace the contact's phone number [without international prefix] and you can customize the contact name that will appear in the created directory.

i added the <span class="inline-path">--page-size 200</span> suffix to the script to avoid making the created html page too heavy, useful especially for conversations rich in content.

as for groups, the procedure is quite similar, but you need to obtain the list of the relevant <span class="inline-path">chat_id</span>, <span class="inline-path">chat_jid</span> and <span class="inline-path">group_name</span>.

to do this, again via cmd or powershell, you first need to download [sqlite](https://sqlite.org/download.html){:target="_blank"} [for me the `.zip` file of `sqlite-tools-win-x64`] and place the files contained in the <span class="inline-path">.zip</span> under <span class="inline-path">C:</span> in the <span class="inline-path">\sqlite</span> directory.

once done, you also need to add that folder to the path of the [environment variables]({{ '/assets/files/WA-export/PATH-sqlite.png' | relative_url }}){:target="_blank"} of the system, and then run from cmd or powershell the command:

```sql
sqlite3 -header -csv msgstore.db "
SELECT
c._id AS chat_id,
j.raw_string AS chat_jid,
c.subject AS group_name
FROM chat c
JOIN jid j
ON c.jid_row_id = j._id
WHERE j.raw_string LIKE '%@g.us'
ORDER BY c._id ASC;
" > gruppi_whatsapp.csv
```

you will get a csv file with all the groups present in the whatsapp database, to use as a matrix for exporting chats and related attachments.

to do this, you use python again with this command:

```bash
py wa_single_chat_exporter.py --db msgstore.db --media-root Media --jid 333333333333-1234567890@g.us --output-dir output\group-1234567890 --title "group name"
```

you obviously need to replace the jid with the one obtained from the <span class="inline-path">.csv</span> file obtained with sqlite, and you can customize the output directory name by replacing <span class="inline-path">group name</span>.

in this way we will have offline, in navigable html format and with the style of a bubble chat, including audio, video and image attachments, every important conversation that was archived on the whatsapp app.

[here]({{ '/assets/files/WA-export/chat/example.html' | relative_url }}){:target="_blank"} an example.