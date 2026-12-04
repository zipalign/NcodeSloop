---
layout: post
title: "Create a navigable web page from your WhatsApp chats"
date: 2026-12-04 12:00:00 +0100
lang: en
ref: wa-export
description: "Create a navigable web page from your WhatsApp chats"
article: true
categories:
  - howto
  - whatsapp
---

In my slow but steady journey of disconnecting and emancipating myself from big tech, I found and refined a system suited to my specific case for exporting chats with my WhatsApp contacts.

Inside there are 15 years of life, and they have always been at extreme risk during every firmware and phone change I have made over time. I have however managed to preserve everything, at least for 90%, and now I want to archive the most important chats in a way that I am not always tied to using that messaging platform to search for old conversations.

The fundamental requirement to proceed is having obtained root permissions on your phone. Without them, the export would require an additional archive decoding step. I tried, but personally I did not succeed. Most likely I made a mistake in the decryption script, but rather than waste time debugging, I preferred to take the easy route, since from the very day I bought my phone I unlocked the bootloader and obtained root privileges with Magisk.

You therefore need to extract these 2 files from the phone:

- `msgstore.db`
- `wa.db`

Both archived under `/data/data/com.whatsapp/databases` [directory navigable only with root permissions].

Once the files have been extracted from their save path, they need to be copied to a directory on the PC.

I still use a Windows 10 machine, I am obviously considering switching to a GNU/Linux distro to get back those vibes I loved so much back in 2008, but it is still a work in progress project.

The two files above need to be placed in the root of a directory created for this purpose [preferably at a short path, like `X:\WA-Export`].

Also inside that directory, you need to copy the `/Media` directory present at the path `Android/media/com.whatsapp/WhatsApp`. This directory is navigable on the phone even without root permissions, but since both in terms of size and number of files and subdirectories allocated it is a rather cumbersome folder to copy out of the phone with a simple USB cable, I found an alternative method.

Using [Autosync by ttxapps](https://play.google.com/store/apps/details?id=com.ttxapps.autosync){:target="_blank"}, I configured a directory on my pCloud account to automatically sync with that path. In this way the files and the original storage structure are kept intact and I also have a backup copy on the cloud.

Since that same directory on pCloud can also be synced to the PC, it is much faster and more convenient to already have a copy ready on the computer to copy-paste into the export directory, like `X:\WA-Export`.

To sum up, I will have a directory called `WA-Export` containing the WhatsApp `\Media` directory, exported from the phone, and the two `.db` files exported from the directory accessible only with root permissions.

Now I need to copy 2 more files inside it:

- [This Python script]({{ '/assets/files/WA-export/wa_single_chat_exporter.py' | relative_url }}){:target="_blank"} [you obviously need to have [Python](https://www.python.org/downloads/){:target="_blank"} installed on your machine and add it to the [PATH]({{ '/assets/files/WA-export/PATH-python.png' | relative_url }}){:target="_blank"} in the environment variables]
- The [`.json` file]({{ '/assets/files/WA-export/legacy_emoji_map.json' | relative_url }}){:target="_blank"} with the emoji map

Now everything is ready to start the export.

The command to run via cmd or PowerShell is the following:

```bash
py wa_single_chat_exporter.py --db msgstore.db --wa-db wa.db --media-root Media --phone 3333333333 --output-dir output\chat-3333333333 --title "Contact Name" --page-size 200
```

You obviously need to replace the contact's phone number [without international prefix] and you can customize the contact name that will appear in the created directory.

I added the `--page-size 200` suffix to the script to avoid making the created HTML page too heavy, useful especially for conversations rich in content.

As for groups, the procedure is quite similar, but you need to obtain the list of the relevant `chat_id`, `chat_jid` and `group_name`.

To do this, again via cmd or PowerShell, you first need to download [SQLite](https://sqlite.org/download.html){:target="_blank"} [for me the `.zip` file of `sqlite-tools-win-x64`] and place the files contained in the `.zip` under `C:` in the `\sqlite` directory.

Once done, you also need to add that folder to the PATH of the [environment variables]({{ '/assets/files/WA-export/PATH-sqlite.png' | relative_url }}){:target="_blank"} of the system, and then run from cmd or PowerShell the command:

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

You will get a CSV file with all the groups present in the WhatsApp database, to use as a matrix for exporting chats and related attachments.

To do this, you use Python again with this command:

```bash
py wa_single_chat_exporter.py --db msgstore.db --media-root Media --jid 333333333333-1234567890@g.us --output-dir output\group-1234567890 --title "Group Name"
```

You obviously need to replace the JID with the one obtained from the `.csv` file obtained with SQLite, and you can customize the output directory name by replacing `Group Name`.

In this way we will have offline, in navigable HTML format and with the style of a bubble chat, including audio, video and image attachments, every important conversation that was archived on the WhatsApp app.

[Here]({{ '/assets/files/WA-export/chat/example.html' | relative_url }}){:target="_blank"} an example.