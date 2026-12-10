---
layout: post
title: "how to create a browsable web page from your whatsapp chats"
date: 2026-08-24
lang: en
ref: wa-export
description: "how to create a browsable web page from your whatsapp chats"
article: true
categories: [howto, android, whatsapp]
---

## breaking free from meta and safeguarding memories

on my slow but steady path of disconnecting from big tech and breaking free of it, I've found and fine-tuned a system that fits my specific case for exporting the chats with my whatsapp contacts.
there are 15 years of my life in there, and they've always been extremely at risk through every firmware and phone change I've ever gone through over the years. still, I managed to preserve everything, or at least a good 90% of it, and now I want to archive the most important chats so that I'm no longer tied to that messaging platform every time I want to dig up old conversations.

**work in progress:** the procedure described in this article is still under development and isn't 100% complete. it works in my specific case, but it might not cover every situation, whatsapp version or phone setup, and some steps might change or be expanded in the future. the article will be updated as the method gets refined.

## preliminary steps

the one hard requirement to follow along is having root access on your phone. without it, the export would need an extra step to decrypt the archive. I tried, but personally I didn't manage it. most likely I got something wrong in the decryption script, but rather than waste time debugging I chose the easy way out, since I've unlocked the bootloader and rooted my phone with magisk since the very day I bought it.

so we need to pull these 2 files off the phone:

- <span class="inline-path">msgstore.db</span> [the messages]
- <span class="inline-path">wa.db</span> [the address book, which the script uses to get contact names]

both stored under <span class="inline-path">/data/data/com.whatsapp/databases</span> [a directory you can only browse with root access].

**mind your privacy:** these two files, and the html pages generated from them, contain private conversations. it's best to keep them on an encrypted disk, or at least in a directory that isn't synced or published anywhere.

## setting up the directory on the PC

once the files are out of their original location, they need to be copied to a directory on the PC.
I'm still on a windows 10 machine, and I'm obviously thinking about moving to a GNU/Linux distro to get back those vibes I loved so much back in 2008, but that's still a work in progress.
the two files above go in the root of a directory created for the occasion [ideally with a short path, like <span class="inline-path">X:\WA-Export</span>].
inside that same directory you then need to copy the <span class="inline-path">/Media</span> directory found at <span class="inline-path">Android/media/com.whatsapp/WhatsApp</span> [from android 11 onward the directory is the one shown here. on older phones, or older installations, it's in <span class="inline-path">WhatsApp/Media</span> in the root of the internal storage].

### copying the /Media directory

this directory can be browsed on the phone even without root, but given its size and the sheer number of files and subdirectories it holds, it's rather painful to copy off the phone with a plain USB cable over MTP, so I found an alternative:
using [autosync](https://metactrl.com/){:target="_blank"} by metaCTRL, I set up a directory on one of my private cloud services to sync automatically with that path. this way the files and the original storage structure stay intact, and on top of that I get a cloud backup copy.
since I can also sync that same cloud directory to the PC, it's much quicker and easier to have a ready-made copy on the computer to copy and paste into the export directory, like <span class="inline-path">X:\WA-Export</span>.

### the script files

to recap, I'll have a directory called <span class="inline-path">WA-Export</span> containing whatsapp's <span class="inline-path">\Media</span> directory, exported from the phone, and the two <span class="inline-path">.db</span> files pulled from the directory that's only accessible with root.
now I need to copy two more files into it:

- [this python script]({{ '/assets/files/WA-export/wa_chat_exporter.py' | relative_url }}){:target="_blank"} [you obviously need [python](https://www.python.org/downloads/){:target="_blank"} installed on your machine, and you need to add it to the [path](#){: .text-popup-link data-popup-text="to add python to your environment variables on windows, go to control panel > system > advanced system settings > environment variables, then edit the PATH variable and add python's install path, for example C:\Python3x. make sure to restart the command prompt for the changes to take effect" } in the environment variables]
- the [<span class="inline-path">.json</span> file]({{ '/assets/files/WA-export/legacy_emoji_map.json' | relative_url }}){:target="_blank"} with the emoji map

## exporting a contact's chat

now we have everything we need to start the export.
the command to run in cmd or powershell is the following [the values are just examples]:

```bash
py wa_chat_exporter.py --db msgstore.db --wa-db wa.db --media-root Media --phone 3331234567 --output-dir output\chat-3331234567 --title "Contact Name" --page-size 200
```

you obviously need to swap the example phone number for your contact's [without the country code]. with <span class="inline-path">--title</span> you can customize the contact name that will appear at the top of the generated html pages [if you leave it out, the script uses the name from the address book].
I added the <span class="inline-path">--page-size 200</span> option to the script to keep the generated html page from getting too heavy, which is especially handy for conversations packed with content: the chat gets split into multiple pages of 200 messages each, with links to move between them.

## exporting a group

groups work in a pretty similar way, but instead of the phone number you need the group's <span class="inline-path">jid</span>, which always looks like <span class="inline-path">...@g.us</span>.
to get it, just ask the script to list all the groups in the database:

```bash
py wa_chat_exporter.py --db msgstore.db --list-groups
```

it will print a list with <span class="inline-path">chat_id</span>, <span class="inline-path">chat_jid</span> and <span class="inline-path">group_name</span>, and also save it to a file called <span class="inline-path">whatsapp_groups.csv</span> in the same directory, which you can open with excel. the value in the <span class="inline-path">chat_jid</span> column is the one to use in the export command:

```bash
py wa_chat_exporter.py --db msgstore.db --media-root Media --jid 3331234567-1234567890@g.us --output-dir output\group-1234567890 --title "Group Name" --page-size 200
```

obviously you need to replace the example jid with that of the group you want to export, and you can customize the name shown at the top of the pages by replacing <span class="inline-path">Group Name</span>. in group chats, each received message also shows who sent it.

## the result

this way we'll have, offline, in browsable html format and styled like a bubble chat, with audio, video and image attachments included, every important conversation that used to live inside the whatsapp app.
[here]({{ '/assets/files/WA-export/chat/example_en.html' | relative_url }}){:target="_blank"} is a sample page showing what a chat will look like after the export [it's not a snippet of a real chat, since sharing that kind of data without consent would be a criminal offense].

a reminder that this procedure is still a *work in progress*: some elements of the chats might not be handled perfectly, and the script is constantly evolving. if something doesn't work as expected in a particular case, the result might differ from the one shown in the example.