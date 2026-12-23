# Our workflow

How we went from three ordinary TVs to simple ones, working with an AI assistant (Claude Code) on a PC. One TV at a time.

## 1. Identify

- Read the model from the label or the network, before following any guide.
- Try `http://TV-IP:8001/api/v2/`. An answer means Tizen. If not, use UPnP discovery.
- Note the firmware version. Only read, change nothing yet.

## 2. Clean with the remote

- Turn off ACR, interest-based ads and automatic updates.
- Delete unused apps.
- Set an ad-blocking [DNS](dns.md).

For an older non-Tizen TV, this is where it ends. See [UE32J4500](orsay-j4500.md).

## 3. Install apps (Tizen only)

- Turn on Developer Mode, restart the TV, check that port 26101 is open.
- Create the Samsung certificate in Apps2Samsung. Back it up and keep it private.
- Uninstall the stock YouTube app if it conflicts, then install the official TizenTube.
- Install the home screen. Details: [TQ55Q68DAUXXC](tizen-q68d.md).

## 4. Build the home screen

- Start from an existing open-source app instead of writing a new one.
- Keep our changes in separate files, applied by a [build script](../glass-home/build.py) to one fixed upstream version. The script stops if the upstream code is not what it expects.
- Test in Chrome first: buttons, Back, errors, screenshots. Then install on the TV.

## 5. Test and write down

- Check: no ads, sound and picture, Back, standby, full restart.
- Write what worked, what failed and what is still [unconfirmed](to-confirm.md).

## What we tried and dropped

| Idea | Why |
|---|---|
| Fire, ocean and forest videos with sound | 100 MB, and photos were enough |
| Opening a chosen video directly in TizenTube | The link was ignored on our TV |
| TizenBrew | Standalone TizenTube is simpler |
| TV-Store on the TV | Experimental, and it copies certificates to the TV |
| Controlling the 2015 TV from a PC | Only YouTube could be opened and closed |
| Servers for ad-free YouTube on the 2015 TV | The TV must work without a PC or phone |

## Before sharing anything

- Write public pages fresh instead of copying private notes.
- Search text **and** the inside of app files for your city, IP addresses, emails and names.
- Check photos for hidden location data. Take screenshots with example settings.
- Use GitHub's no-reply email for commits. Never upload certificates.
