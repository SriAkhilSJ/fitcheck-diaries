"""Build Phase 1 per-reel reports, transcripts, inventory and evidence copies.

Inputs: data/reel_metadata.json + reel_analysis/<id>/watchreel/report.json
(fetched 2026-12-24 with WatchReel 0.8.1). The NOTES dict below holds the
analyst's frame-level observations from the contact sheets + report facts.
"""

from __future__ import annotations

import csv
import json
import shutil
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
META = json.loads((ROOT / "data" / "reel_metadata.json").read_text(encoding="utf-8"))

NOTES = {
    "DfojQYwxdpJ": {
        "category": "Outfit inspiration / lookbook (5 looks)",
        "hook_type": "Question + numbered promise (winter styling) + visual '?' prop",
        "hook_visual": "Frame 0.10s: AI presenter (white shirt, featureless face) cropped at bottom on flat cream; open-palm gesture; no product yet. 3.75s: black tee fades in above blue jeans (flat-lay build).",
        "hook_speech": "Hindi VO starts at 0.0s asking which look to wear in winter with 5 outfit combinations (caption line 1 mirrors it).",
        "outfits": [
            "Look 1 - Brown Suede Look: black t-shirt + blue jeans + brown suede jacket + sneakers",
            "Look 2 - Clean Black Look: white t-shirt + black jeans + black denim jacket + white sneakers",
            "Look 3 - Premium Look: black pants + grey zipper sweater + white sneakers",
            "Look 4 - Classy Look: white t-shirt + black jeans + leather jacket + Chelsea boots",
            "Look 5 - Royal Winter Look: black turtleneck + black trousers + grey long coat + Chelsea boots",
        ],
        "fashion_notes": "Warm cream studio background with soft shadow; flat-lay cut-outs assemble piece by piece then resolve to the same AI model in a pose (single / multi-pose). Colours are neutral (black, grey, cream, brown) with blue denim; no visible brand logos. Styling note: jackets/sweaters over base tee; Chelsea boots pair with leather jacket and long coat. Seasonal: winter.",
        "timeline": [
            ("0.0-3.8s", "Presenter cropped bottom; open palm; then black tee + blue jeans cut-outs appear", "Speech starts 0.0s (Hindi VO)", "No OCR text", "Intro promise", "Soft appearance / no hard cut"),
            ("5.8-9.0s", "Brown suede jacket added; model wears look 1 (brown suede, jeans, white sneakers); brief motion-blur transition", "VO describes look 1", "No OCR", "Outfit reveal", "Whip/motion blur, then cut"),
            ("11.6-19.0s", "White tee + black jeans + black denim jacket + white sneakers flat-lay; model wears look 2", "VO describes look 2", "No OCR", "Outfit 2 reveal", "Cut ~13.2s"),
            ("20.3-25.8s", "Black pants + grey zip sweater + white sneakers flat-lay; model in look 3", "VO describes look 3", "No OCR", "Outfit 3 reveal", "Cut ~20.2/23.5s"),
            ("27.7-33.5s", "Look 4 flat-lay (white tee, black jeans, leather jacket, Chelsea boots); motion blur close-up of presenter pointing", "VO describes look 4", "No OCR", "Outfit 4 reveal + presenter beat", "Cuts ~28.8/32.2/33.5s"),
            ("35.0-41.2s", "Black turtleneck + black trousers + grey long coat + Chelsea boots; full model", "VO describes look 5", "No OCR", "Outfit 5 reveal", "Cuts ~35.0/37.8/41.2s"),
            ("44.0-48.5s", "Presenter white shirt open hands; then holding tablet showing a dark channel page", "VO mentions products tracked / channel", "OCR none before 49s", "Bridge to CTA", "Cuts ~44.0/45.5/47.5s"),
            ("49.2-53.7s", "Screen recording: dark chat/channel UI showing link previews and Flipkart URLs; 'W.D updates' channel visible", "VO says links to every video's items are available first", "OCR: 'W.D updates', 'Online at Filipkart.com', 'dl.fipkart.com/s/...' (OCR draft)", "End screen showing where links live", "Cut ~49.2s; ends without follow card"),
        ],
        "structure": "Hook (0-3s) -> 5 sequential flat-lay-to-model look reveals (~8-10s each) -> presenter bridge -> screen-recording proof of link channel. No spoken CTA keyword; caption asks no keyword, instead links are directed to tracked channel first-comment flow (as shown).",
        "cta": "On-screen end recording directs to channel/link posts; no explicit 'comment X' on this reel. Page/caption hashtags only; comments sample mostly 'Link'.",
        "caption_notes": "Hook question in Hinglish/Hindi (Devanagari) + numbered list of 5 looks with garment bullets + keyword block + long-tail keyword paragraph + 5 hashtags (#winterwear #fashion #outfitinspiration #OutfitIdeas #winterseason).",
        "audience_notes": "1128 comments; sampled 11 comments, 8 were 'Link'-type requests and 2 praise emojis. Sample is tiny and not representative of all commenters.",
        "editing_audio_notes": "30 detected cuts (5.59/10s); 3 pauses; 180.8 WPM; OCR text only on 10% of keyframes (end screen recording). Audio classified speech 100% (VO-led); page audio attribution: The Weeknd/Madonna 'Popular'. Loudness -15.0 LUFS integrated, true peak +2.8 dBFS (WatchReel measurement).",
        "limitations": "ASR small model; transcript is automatically recognized (Hindi/Hinglish) and contains errors; values are machine transcript, not verbatim quotes. Keyframes sampled (40); not continuous viewing.",
    },
    "DhSLaBjxbuf": {
        "category": "Outfit inspiration / lookbook (5 layered looks)",
        "hook_type": "Trend/occasion promise + title card (sweater + shirt, 5 layered looks)",
        "hook_visual": "Frame 0.10s: AI model (featureless face, dark band across eyes) walking toward camera in blue cable-knit cricket vest over white shirt, black wide trousers; studio cream industrial background with window light.",
        "hook_speech": "Hinglish VO starts at 0.0s: 'Sweater ke andar shirt...' promise of 5 layered looks; caption line 1 same.",
        "outfits": [
            "Look 1 - College Wala: white shirt + black wide trouser + blue cricket vest + black penny loafers",
            "Look 2 - Old Money Vibe: striped shirt + cream pleated trouser + navy sweater + brown loafers",
            "Look 3 - Weekend Look: white shirt + beige chinos + brown belt + olive sweater + tweed jacket",
            "Look 4 - Street Style: white shirt + charcoal baggy jeans + grey oversized sweater + grey sneakers",
            "Look 5 - All Black Sharp: striped shirt + black wide trouser + black overshirt + black penny loafers",
        ],
        "fashion_notes": "Layering focus (shirt under sweater/vest; turtleneck/overshirt under jacket in later looks); neutral/earth palette plus navy and black; loose/wide trousers with loafers/sneakers. Small white garment call-out cards beside the model; top-left title block and look label; AI models remain clean-shaven, featureless faces; warm cream studio with window shadows. Seasonal winter. Caption ends with 'Ek white shirt, teen looks. Layering ka yahi kamaal hai' (creator claim).",
        "timeline": [
            ("0.0-3.8s", "Model walks in blue cricket vest over white shirt; big top-left text 'sweater + shirt / 5 LAYERED LOOKS'", "VO begins; speech 0.0-1.5s", "OCR/overlay: sweater + shirt, 5 LAYERED LOOKS", "Hook/title", "Hard cut ~3.8s"),
            ("5.6-11.5s", "Look 1 COLLEGE: white shirt, black wide trouser, blue cricket vest, black loafers; garment cards appear", "VO describes look 1", "Overlay: look 1 COLLEGE WALA + garment labels", "Look reveal", "Cuts ~8.8/10.0s"),
            ("14.1-17.2s", "Look 2 OLD MONEY VIBE: striped shirt + cream trouser + navy sweater + brown loafers", "VO names look 2", "Overlay: look 2 OLD MONEY VIBE + labels", "Look reveal", "Hard cut"),
            ("19.2-25.1s", "Look 3 WEEKEND LOOK: white shirt + beige chinos + olive sweater + tweed jacket", "VO describes look 3", "Overlay: look 3 WEEKEND LOOK + labels", "Look reveal", "Cuts"),
            ("28.2-34.0s", "Look 4 STREET STYLE: white shirt + charcoal baggy jeans + grey oversized sweater + grey sneakers", "VO describes look 4", "Overlay: look 4 STREET STYLE + labels", "Look reveal", "Cuts"),
            ("39.2-44.5s", "Look 5 ALL BLACK SHARP: striped shirt + black wide trouser + black overshirt + black penny loafers", "VO describes look 5", "Overlay: look 5 ALL BLACK SHARP", "Look reveal", "Cut"),
            ("45.5-50.0s", "End card: 5 outfit thumbnails; 'saare kapdon ke LINK CHAHIYE?' + yellow bar 'COMMENT \"LAYER\"' + 'FOLLOW Wearing Diaries'", "VO: link chahiye? comment karo layer... follow", "OCR: LINK CHAHIYE?, COMMENT \"LAYER\", FOLLOW Wearing Diaries", "CTA", "Cut to end card"),
        ],
        "structure": "Hook/title -> 5 sequential look reveals with overlay callouts -> end-card grid + keyword comment CTA ('LAYER') + follow pill. Continuous background music/VO.",
        "cta": "Comment 'LAYER' for links; follow Wearing Diaries (end card + spoken). Comments sample dominated by 'Layer'.",
        "caption_notes": "Hinglish hook + 5 numbered looks with full garment lists + 'Comment karo LAYER' + save prompt + 5 hashtags (#mensfashion #layering #oldmoney #winteroutfits #wearingdiaries).",
        "audience_notes": "369 comments; 11-12 sampled are 'Layer' keyword replies (comment sample) - consistent with the keyword CTA; 7,252 likes.",
        "editing_audio_notes": "16 detected cuts (3.15/10s); 138.4 WPM; OCR text share 0.93; word-caption flag not treated as exact; audio classified speech 98% / music 2%; loudness -14.1 LUFS; page shows 'Original audio'.",
        "limitations": "ASR model 'base' mislabelled language as English in report while speech is Hinglish; transcript is rough. 'AI content' label not shown in the logged-out header scrape (visuals are clearly AI-rendered); cannot confirm absence.",
    },
    "DhAdvzwxxL3": {
        "category": "Styling tips / fashion mistakes (how to look taller)",
        "hook_type": "Problem-solution question ('Short height?')",
        "hook_visual": "Frame 0.10s: single AI model (white tee, black trousers) small at bottom of flat cream canvas; 3.75s: two models side by side, baggy grey jeans marked red X vs light blue straight jeans marked green check.",
        "hook_speech": "VO: 'Apni kam height ko lamba dikhane ka sabse aasan tareeka...' (caption line 1 'Short height? Dress smarter and look taller!').",
        "outfits": [
            "Reference AI presenter: black shirt + brown trousers",
            "Models: white shirt / black shirt + blue straight/light-blue jeans vs baggy grey jeans",
            "Vertical-stripe shirts (blue/white) vs horizontal stripe example",
            "Footwear: brown loafers and black/white sneakers; chunky sneakers framed as less ideal",
        ],
        "fashion_notes": "Rule-based explainer: (1) pants end at ankle, avoid extra fabric stacking; (2) straight-fit jeans/pants only; (3) vertical-stripe shirts, not horizontal; (4) avoid bulky white shoes, choose loafers/flat sneakers; (5) shoulder/sleeve fit. Red hand-drawn X, red circles, green checks, 'Extra Fabric' black label, measuring scale graphic. Lookbook style not; cream canvas with real-looking AI photo cutouts.",
        "timeline": [
            ("0.0-3.8s", "AI model white tee/black trousers at bottom; 3.75s two models with baggy vs straight jeans, red X / green check", "VO hook (Hindi)", "No OCR until ~9.8s", "Hook/problem framing", "Cut 3.8s"),
            ("6.2-15.6s", "Presenter black shirt points at camera; pointing phone; models in jeans; red circles at waist/knee", "VO rule 1-2", "OCR: 'Extra Fabric (Stacking)' at 37s etc.", "Rule demonstration", "Cuts 4.8/6.2/8.0/8.8/9.8/12.0/13.8s"),
            ("17.0-24.0s", "Two models front/side at ankles; measuring-scale model; whirl/motion-blur transition", "VO rule 2-3", "No OCR (text labels on some frames)", "Rule demos", "Many cuts + blur transition"),
            ("27.0-33.0s", "White/blue shirts comparison; striped shirt marked 'Vertical stripe shirt ✅' vs horizontal '🚫'; 'Yad Rakhna' card at 45.6s", "VO rule 4-5", "OCR: Extra Fabric, Stacking, Yaad Rakhna, Vertical stripe shirt", "Rule 4-5", "Cuts"),
            ("40.2-46.0s", "Presenter holds striped shirt; models; shoes images at bottom (brown loafers, black/white sneakers); 'Yad Rakhna' card", "VO rule tips", "OCR: Yaad Rakhna, Vertical stripe shirt", "Footwear rule + recap", "Motion blur/cuts"),
            ("48.0-63.6s", "Presenter black shirt gestures; end screen recording of IG profile dashboard showing '3.1Cr views in last 30 days' (creator's own screen)", "VO sign-off + follow", "OCR profile/dashboard text; 'WEARING 134 93K'", "Ending CTA", "Cuts at 49.2-62.5s"),
        ],
        "structure": "Problem hook -> 5 ordered styling rules, each with visual comparison (red X/green check) -> recap card 'Yaad Rakhna' -> creator dashboard/profile end screen. No dedicated comment-keyword end card observed.",
        "cta": "Follow Wearing Diaries (spoken); caption has no comment keyword; comments include 'Link' requests and critical replies.",
        "caption_notes": "Hinglish caption listing 4 bullet rules + keyword paragraph + 5 hashtags (#shortheight #fashionmistakes #manfashion #stylingtips #fashion).",
        "audience_notes": "29,267 likes / 62 comments (like-heavy, low comment rate). Sampled comments: 'Link' requests (6/12), praise, some negative/critical remarks about the content style; one comment asks about AI voiceover.",
        "editing_audio_notes": "29 detected cuts (4.56/10s); 166.7 WPM; OCR text on 12% of keyframes; motion blur/whip transitions between demos; audio classified speech 100%; loudness -14.9 LUFS; page 'Original audio'.",
        "limitations": "Base ASR transcript; garbled mid-section; rely on caption/OCR/frames. The '3.1Cr views in 30 days' text is shown in the creator's own dashboard recording - not independently verified.",
    },
    "DhP7zZNRBG_": {
        "category": "Product showcase / wardrobe listicle (10 jackets, 10 occasions)",
        "hook_type": "Numbered list + occasion promise ('10 jackets, 10 mauke')",
        "hook_visual": "Frame 0.10s: AI model (blank face, white tee, light-blue baggy jeans, white sneakers, watch) on beige-pink studio gradient; bold black text top-right '10 JACKETS'; 'KAB KAUNSI?' pill at 2.2s.",
        "hook_speech": "Hindi VO at 0.0s starts listing 10 jackets and when to wear them (65 words, 125 WPM).",
        "outfits": [
            "Base outfit constant: white tee + light-blue baggy jeans + white sneakers + watch",
            "10 jackets: Denim (01/10), Bomber (02/10), Track jacket (03/10), Varsity (04/10), Overshirt (05/10), Puffer (06/10), Suede (07/10), Leather (08/10), Blazer (09/10), Overcoat (10/10)",
            "Occasion tags: College, Doston ke saath, Travel, College fest, Casual office, Kadak sardi, Date night, Night out, Interview/office, Shaadi/party",
        ],
        "fashion_notes": "One model, one base outfit, ten outerwear swaps - the jacket is the only visual variable. Colours: olive, light/dark denim, navy with white sleeve stripes, maroon/cream varsity, brown overshirt, black puffer, brown suede, dark leather, charcoal blazer, camel overcoat. Consistent pose (hands in pockets / walking); studio shadow play on beige-pink gradient. Strong template for 'one base, many pieces' in tiny production time (10 outfit reveals in 32s).",
        "timeline": [
            ("0.0-2.2s", "Model in olive bomber, white tee, light-blue jeans, white sneakers; '10 JACKETS' top-right", "VO starts listing", "OCR: 10 JACKETS / KAB KAUNSI?", "Hook", "Cut/transition ~2.2s"),
            ("2.2-5.8s", "Light denim jacket, then dark denim jacket; 'DENIM 01/10' + College pill, then 'BOMBER 02/10' + Doston ke saath", "VO maps jacket to occasion", "OCR: DENIM 01/10, BOMBER 02/10, College, Doston ke saath", "Jacket 1-2 (outfit swap while model/pose static)", "Per-jacket change; scene detector did NOT register these swaps"),
            ("7.3-13.7s", "Track jacket 03/10 (Travel), Varsity 04/10 (College fest), Overshirt 05/10 (Casual office), Puffer 06/10 (Kadak sardi)", "VO continues", "OCR: TRACK JACKET 03/10, VARSITY 04/10, OVERSHIRT 05/10, PUFFER 06/10 + tags", "Jackets 3-6", "Outfit swap ~2s intervals"),
            ("15.8-23.0s", "Suede 07/10 (Date night), Leather 08/10 (Night out), Blazer 09/10 (Interview / office), Overcoat 10/10 (Shaadi / party)", "VO continues", "OCR labels + occasion pills", "Jackets 7-10", "Outfit swaps; 1 detected cut 23.25s"),
            ("23.2-31.2s", "End card: 'SAARI JACKETS KE LINK' + 2x5 thumbnail grid of all 10 jackets; 'KAM PRICE MEIN'; black bar 'COMMENT \"JACKET\" 👇'; 'FOLLOW Wearing Diaries' pill appears", "VO: links found at low price, comment JACKET, follow", "OCR: SAARI JACKETS KE LINK, BOMBER..., KAM PRICE MEIN, COMMENT \"JACKET\", FOLLOW Wearing Diaries", "CTA / end card", "Cut at 23.25s"),
        ],
        "structure": "Title hook -> 10 rapid jacket reveals with number + occasion -> end-card grid + keyword CTA + follow. Strong loop of repeated outfit swaps on identical background.",
        "cta": "Comment 'JACKET' for links; follow Wearing Diaries. Hashtags #mensfashion #jackets #winteroutfits #mensstyle #indianmensfashion.",
        "caption_notes": "Hinglish hook + numbered list mapping each jacket to an occasion + 'Saari jackets ke link kam price mein dhoondh liye hain' + 'Link chahiye? Comment karo \"JACKET\"' + 5 hashtags.",
        "audience_notes": "7,560 likes / 1,118 comments. Sampled 12 comments: 10 contain 'Jacket'/'Jacket 🧥', 1 'Link', 1 emoji. Visible comment section is flooded with keyword replies, matching the CTA; not evidence of purchases.",
        "editing_audio_notes": "WatchReel scene detector caught only 1 cut at 23.25s (0.31/10s) although frames show ~10 outfit changes every ~2s - scene detector missed same-pose/same-background outfit swaps (verified via keyframes). OCR text on 93% of keyframes; word-by-word captions true; WPM 125.4; audio classified speech 100%; loudness -14.1 LUFS; page audio attribution Flipperachi•FA9LA (track presence not audibly verified).",
        "limitations": "Only 40 sampled keyframes; ASR small (transcript usable but not verbatim); detected-cut count undercounts visual swaps; we did not listen to audio directly.",
    },
    "DhKzBhMxjKv": {
        "category": "Product matching guide / styling tips (shoes for 7 pants)",
        "hook_type": "Question + numbered saveable list ('kis pant ke saath kaunse shoes')",
        "hook_visual": "Frame 0.10s: flat cream canvas with faint blur; 3.25s: white linen trousers flat-lay with black boots + black/white sneakers below and a green check top; then No.1 title.",
        "hook_speech": "Hinglish VO starts 0.0s: which shoes to wear with which pants and which to avoid; '7 combinations'.",
        "outfits": [
            "No.1 Jeans: white sneakers / brown loafers (green check); shiny black formal shoe (red X)",
            "No.2 Cargo pants: grey chunky sneakers / black combat boots; brown loafers (X)",
            "No.3 Formal trousers: brown derby / black oxford; white chunky sneakers + black/red sneakers (X)",
            "No.4 Chinos: black loafers / white sneakers; red-black sporty shoe (X)",
            "No.5 Baggy pants: grey chunky sneakers / grey-white sneakers",
            "No.6 Joggers: black running shoes / blue trainers; formal shoes (X)",
            "No.7 Linen pants: brown loafers / beige mules",
        ],
        "fashion_notes": "Flat-lay pants cutout with shoe product cutouts; yellow outline 'No.X' top-centre; white outlined pant labels; green ticks / red X hand-drawn marks. No human model in main body; presenter appears briefly at end (black shirt, brown trousers) amid snapshot/phone motion graphics. Colour palette cream + pastel garment cutouts. Category: footwear-to-pants matching, easily executable AI product composite.",
        "timeline": [
            ("0.0-6.3s", "Blurred flat-lay; white trousers with boots/sneakers; 'No.1' title appears", "VO hook + intro", "OCR: No.1, Jeans (8.5-12s)", "Hook + No.1 setup", "Cuts at 3.2/4.5s"),
            ("8.5-12.0s", "Dark jeans cutout + white sneakers + brown loafers (green ✓) + black formal (red X); 'No.1 Jeans'", "VO explains jeans shoes", "OCR: No.1 Jeans, green check marks / red X drawn", "Item 1", "Cut 6.8/13.2s"),
            ("15.2-20.5s", "Khaki cargo pants + grey sneakers + black combat boots + brown loafers (X); 'No.2 Cargo pants'", "VO", "OCR: No.2 Cargo pants", "Item 2", "Cuts"),
            ("22.0-28.5s", "Black formal trousers + brown derby + black oxford + sneakers (X); 'No.3 Formal trouser'", "VO", "OCR: No.3 Formal trouser", "Item 3", "Cuts"),
            ("30.0-44.0s", "Chinos + loafers/white sneakers; Baggy pants + grey sneakers; Joggers + running shoes; 'No.4/5/6' titles", "VO", "OCR: No.4/5/6, Chinos, Baggy, Joggers", "Items 4-6", "Cuts 32.8/33.8/39.2/40.0s"),
            ("45.0-50.0s", "Linen pants + brown loafers + beige mules; 'No.7 Linen pants'", "VO", "OCR: No.7, Lenin [OCR error for Linen] pants", "Item 7", "Cuts 45.0/45.8/49.8s"),
            ("50.8-57.6s", "Presenter (black shirt, brown trousers) + phone/snapshot blurred transitions; end sign-off", "VO wrap + follow", "No OCR end card text observed", "Ending / follow", "Cuts 50.8/54.2/55.8s"),
        ],
        "structure": "Question hook -> 7 numbered pant-shoe combos with ✓/✗ -> presenter/phone outro. No comment-keyword end card observed in keyframes (caption has no keyword either).",
        "cta": "No keyword CTA in caption; spoken follow Wearing Diaries. Comments include link requests.",
        "caption_notes": "English hook + 7 bullets with emojis + keyword paragraph + long title paragraph + 5 hashtags (#shoes #manfashion #rightcombination #pants #fashiontrends).",
        "audience_notes": "11,569 likes / 29 comments. Sample: 5 'Link' requests, praise, and product questions ('Korean trouser', 'wall bottom pants', 'Paisa nahi hai bhai').",
        "editing_audio_notes": "18 cuts (3.12/10s); 137.1 WPM; OCR text share 0.72; word captions flag not relied on; audio speech 93% / music 7%; loudness -15.1 LUFS; one suspect ASR segment. Page audio attribution Starly•Kavkaz.",
        "limitations": "Base ASR transcript; a few ASR glitches; no continuous video inspection (40 sampled frames + measurements).",
    },
    "Dgznha8R9YS": {
        "category": "Product showcase / wardrobe guide (pants fits) + keyword CTA",
        "hook_type": "Problem-solution promise + flash visual (black pant leg) + keyword CTA",
        "hook_visual": "Frame 0.10s: a black trouser leg swings across flat cream; 1.5s: AI model in black shirt + grey baggy jeans mid-walk; quick cuts to a second model lower right.",
        "hook_speech": "Hindi VO: 'Agar tumhe na zyada baggy aur na zyada skinny jeans aur pants pasand hai...' (if you don't like too baggy or too skinny).",
        "outfits": [
            "Straight-fit jeans (dark), relaxed-fit jeans (light blue), straight-fit trousers (black/brown), relaxed-fit pants (black/beige/white)",
            "Models: black shirt + grey baggy jeans; two-model comparison; white shirt + light blue jeans; navy shirt + grey trousers",
            "Presenter: black shirt + brown trousers, pointing at self / holding pants racks",
        ],
        "fashion_notes": "Short 19.9s fit guide: straight/relaxed fit jeans, trousers, and pants; dark + light blue denim, black/beige/white trousers; model poses (walking, hand to head) against cream background with soft shadows. OCR labels: 'Straight fit', 'Relaxed fit', 'Trousers', 'Pants', end card '\"pants\"'. AI visuals; page shows AI content label.",
        "timeline": [
            ("0.0-1.5s", "Black pant leg swings across cream; cut to AI model in black shirt + grey baggy jeans", "VO starts 0.0s", "OCR none until 8s", "Visual hook", "Hard cut at 1.5s (audio cuts not all captured)"),
            ("1.5-4.8s", "Model in baggy jeans; second model smaller lower right; presenter appears", "VO explains the collection", "No OCR", "Problem + collection intro", "Cuts ~2.4/3.8s"),
            ("4.8-6.4s", "Presenter black shirt/brown trousers points at self; holds two racks of pants", "VO", "No OCR", "Presenter beat", "Cut at 4.75s"),
            ("8.0-11.0s", "Two pairs of jeans flat (dark, light blue); 'Straight fit' over them; lower 'Relaxed fit' label", "VO names straight / relaxed fit", "OCR: Straight fit, Relaxed fit", "Fit 1-2", "Cut 8.0s"),
            ("10.1-12.5s", "Black and brown formal trousers; beige/white pants row; model in navy shirt + grey trousers; light blue jeans model", "VO describes trousers + pants", "OCR: Trousers, Pants", "Fit 3-4", "Cuts 10.1-11.8s"),
            ("14.6-17.3s", "Models in light blue jeans and navy shirt/grey trousers; presenter in black/brown", "VO", "No OCR", "More fit poses", "Cuts 14.6/16.2s"),
            ("19.2s", "End card: big quoted '\"pants\"' at top + presenter black shirt/brown trousers palms up", "VO: 'just comment kar do pants'", "OCR: \"pants\"", "Keyword CTA end card", "End frame at 19.25s"),
        ],
        "structure": "Flash hook -> short problem/solution promise -> quick fit examples (straight/relaxed jeans, trousers, pants) -> keyword end card '\"pants\"'. Very compressed (19.9s).",
        "cta": "Comment 'PANTS' for links (caption + spoken + end card); end card omits follow pill but presenter present.",
        "caption_notes": "One-line hook 'Perfect fit, classy look! 👖✨ Comment PANTS for links.' + list of 4 fit types + keyword paragraph + 5 hashtags (#jeans #manfashion #stylingtips #mantrousers #formalpants).",
        "audience_notes": "17,802 likes / 5,046 comments. Sampled 12 comments: 9 'Pants'/'Pants' variants + 1 emoji - keyword CTA visibly drives comment volume; comments/likes ratio ~28% (highest of the 18).",
        "editing_audio_notes": "Cuts 12 (6.03/10s - fast); 177.2 WPM; OCR text share 0.23 (most frames have no OCR text; text appears on labels/end card); audio classified speech 100%; loudness -14.8 LUFS; page audio attribution Flipperachi•FA9LA.",
        "limitations": "Base ASR; keyframes 40 over 20s (dense). Comment sample is small (12 of 5046); no data on actual DM delivery or purchases.",
    },
    "Dg7P0xqTlDx": {
        "category": "Trend-based styling guide (10 jeans fits IN/OUT)",
        "hook_type": "Trend verdict list ('Jeans ke 10 fit, kaunsa IN aur kaunsa OUT?')",
        "hook_visual": "Frame 0.10s: AI model (blank face, plain white tee, dark jeans, white sneakers, belt, watch) standing on beige studio gradient with leaf-shadow lighting; bold black text top-left 'JEANS FITS'.",
        "hook_speech": "VO lists: 'jeans ke fit... any out, skinny, out, slim, out' (caption: '❌ OUT: Skinny, Slim; ✅ IN: Regular, Straight, Relaxed, Baggy, Wide Leg, Boot Cut, Cargo, Carpenter').",
        "outfits": [
            "Constant: white crew-neck t-shirt, black belt, watch, white sneakers; jeans swapped per frame",
            "OUT: Skinny jeans, Slim jeans (red/pink tinted background)",
            "IN: Straight, Relaxed, Wide Leg, Baggy, Boot Cut, Cargo, Carpenter jeans (neutral/green tinted backgrounds)",
        ],
        "fashion_notes": "One model, one pose, jeans silhouette changed per frame; backgrounds tinted red for OUT, green/beige for IN; bold condensed all-caps labels top-left + 'X OUT' pill / green check; end card 'TUMHARA FAVOURITE?' with 8 product thumbnails (Regular, Straight, Relaxed, Baggy, Wide Leg, Boot Cut, Cargo, Carpenter) + 'FOLLOW Wearing Diaries' pill. Minimal wardrobe, fast to replicate with AI image swaps.",
        "timeline": [
            ("0.0-3.5s", "Model in dark slim jeans; titles 'JEANS FITS' -> 'SKINNY' -> red-tinted bg 'SKINNY X OUT'", "VO: skinny out, slim out", "OCR: JEANS FITS, SKINNY, X OUT", "Hook + OUT list", "Hard cut ~2.3s? scene detector missed (1 cut only)"),
            ("3.5-6.2s", "Slim fit, then 'AB TREND MEIN' cut-in overlays on model", "VO continues IN list", "OCR: SLIM X OUT, AB TREND MEIN", "OUT verdicts", "Graphic cut-in"),
            ("6.2-9.6s", "Model switches to straight black jeans ('STRAIGHT'), then relaxed light-blue jeans ('RELAXED')", "VO names IN fits", "OCR: STRAIGHT, RELAXED", "IN fits", "Outfit swaps not detected as cuts"),
            ("9.6-13.5s", "Relaxed blue jeans; 'WIDE LEG' (green tinted bg, ✅ IN); wide-leg light jeans", "VO names wide leg", "OCR: WIDE LEG, VIN, IN check", "IN fits", "Outfit swaps"),
            ("13.5-18.0s", "Models in boot-cut? / cargo grey jeans / carpenter jeans; 'CARPENTER' label; green-tinted IN frame", "VO names boot cut, cargo, carpenter", "OCR: CARPENTER, IN check", "IN fits", "Outfit swaps"),
            ("18.2-23.0s", "End card 'TUMHARA FAVOURITE?' with 8 pant thumbnails + labels + 'COMMENT KARO' + 'FOLLOW Wearing Diaries'", "VO asks favourite + follow", "OCR: TUMHARA FAVOURITE?, REGULAR... CARPENTER, FOLLOW Wearing Diaries", "CTA / end card", "Hard cut/end card"),
        ],
        "structure": "Verdict hook -> OUT fits (2) -> IN fits (8) with background-tint semantics -> end-card grid + comment/follow. Only 41 spoken words; relies on labels + visual swapping.",
        "cta": "Comment your favourite fit (end card 'COMMENT KARO'), follow Wearing Diaries; caption asks 'Save kar lo... Follow'.",
        "caption_notes": "Hinglish hook + two-line IN/OUT verdict list + trend explanation + keyword paragraph + 'Save kar lo...' + 5 hashtags (#JeansFit #MensJeans #BaggyJeans #WideLegJeans #StraightFit).",
        "audience_notes": "8,822 likes / 174 comments. Sample comments: fit preferences (Cargo, Relaxed, Bootcut, Wide leg) + a few link requests; also one comment correcting 'bootcut vs bell bottom'. Low comment count relative to likes.",
        "editing_audio_notes": "WatchReel detected 1 cut at ~? (0.43/10s) despite 8+ visual jeans swaps - scene detector misses same-pose swaps (verified via keyframes). OCR text share 1.0; 112.5 WPM; audio speech 100%; loudness -14.1 LUFS; audio attribution devikonthedecks•Devik - 'Mujhe tumse x Tu tu hai wahi'.",
        "limitations": "Base ASR; scene-detection undercount; keyframes sampled.",
    },
    "DhILyMnxm7e": {
        "category": "Styling tips / fashion mistakes (wedding ethnic wear, short height)",
        "hook_type": "Problem/occasion + '5 mistakes' warning",
        "hook_visual": "Frame 0.10s blank cream; 5.8s heavy motion blur/frame; 8.8s AI presenter (navy shirt, grey trousers, featureless face) pointing up with agenda list.",
        "hook_speech": "VO (Hindi) about short height and 5 wedding styling mistakes - ASR is poor for this reel; caption line 1 reads the promise.",
        "outfits": [
            "Cream embroidered sherwani + matching trousers + beige mojdi (look shown front/back, knee-length arrow)",
            "Comparison models: black shirt + baggy jeans vs cream sherwani set; red curved arrow",
            "Product inset: heel lift insole ('Heel Lift Insole 1.0 inch (2.5cm)')",
            "Presenter: navy shirt + grey trousers, black belt/watch",
        ],
        "fashion_notes": "5 rules from caption: sherwani knee-length or slightly above; trouser slim-straight + clean ankle; same colour family; sleek pointed mojdi; shoulder fit + wrist-length sleeves. Visually: agenda text list, AI sherwani model, real-looking wedding photo insert (frame 2/8), product insole inset, red/green marks, back view of sherwani, heavy motion-blur transitions. Caption ends with a 'SAME OUTFIT. DIFFERENT FIT.' style frame (OCR 71s) with credits '@dressingschool x @itsaaravkhanna' (observed on-screen; not verified relationship).",
        "timeline": [
            ("0.0-5.8s", "Blank cream frame then motion blur texture; no clothing visible", "VO intro (ASR unreliable)", "No OCR", "Cold open/blur transition", "Heavy motion blur ~5.8s"),
            ("8.8-15.8s", "Presenter pointing up; agenda list '1. Sherwani 2. Colour combination 3. Ankle fitting 4. Oversized outfit 5. Secret'; sherwani model with length arrow", "VO lists mistakes", "OCR: agenda list", "Agenda + mistake 1 setup", "Cut 8.8s"),
            ("17.6-23.3s", "Flat-lay sherwani pieces with green check; two models with red curved arrow; dark blur", "VO explains length/colour", "OCR: 'Galti no.2' (21.2s)", "Mistake demos", "Motion blur transitions"),
            ("24.0-35.0s", "Color block/red striped fabric blur; flat-lay sherwani + trousers; AI model in cream sherwani; product insole inset at 51.5s", "VO (mostly garbled ASR)", "OCR: 'Heel Lift Insole 1.0 in (2.5cm)'", "Colour/ankle/fitting demos", "Cuts at 25s, 31.5s, 35s"),
            ("37.1-49.5s", "Black outfit flat-lay + model back view of sherwani + motion blur; white/beige fabric blur", "VO rules 4-5", "OCR: 'Kandhe', 'Sleeves' fragments? not captured in spans", "Sleeves/shoulder rules", "Cuts ~37.0/37.8/41.2/42.5/44.0s"),
            ("53.0-64.8s", "Sherwani model closeups; blurred motion; presenter black shirt pointing at camera", "VO recap", "No OCR", "Recap", "Cuts ~54.2/57.5/58.8/60.2/62.5s"),
            ("65.8-76.6s", "Sherwani model walking; split comparison 'SAME OUTFIT. DIFFERENT FIT...' at 71s; presenter pointing", "VO closing + share/comment height", "OCR at 71s: 'SAME OUTFIT. DIFFERENT FIT. BIG DIFFERENCE...', '@dressingschool X @itsaaravkhanna'", "Payoff comparison + CTA", "Motion blur/cuts"),
        ],
        "structure": "Blur cold open -> presenter agenda (5 points) -> mistake-by-mistake visual demos (sherwani length, colour, ankle/fitting, shoes/insoles, shoulder/sleeve fit) -> comparison card/credit -> presenter close. Very long (76.7s) with heavy blur transitions.",
        "cta": "Comment your height (spoken + caption 'Comment your height' not explicit? caption no keyword line; spoken asks share to friend/comment height); follow Wearing Diaries. Comments ask height advice.",
        "caption_notes": "Hinglish hook 'Short height? शादी में ये 5 styling mistakes कभी मत करना! 🤵🏻✨' + 5 bullet rules + closing line + keyword paragraph + 5 hashtags (#weddingseason #weddingoutfit #stylingtips #outfitideas #wearingdiaries).",
        "audience_notes": "8,428 likes / 20 comments. Sampled comments are height questions/observations ('5.5', height 5.4/6 ft, 'lamba hone ka...'). Low comment-to-like ratio.",
        "editing_audio_notes": "25 cuts (3.26/10s) + many whip/blur transitions between segments; 108.4 WPM; 1 suspect ASR segment; OCR text share 0.10 (mostly sparse text cards); audio speech 91.5% / music 8.5%; loudness -14.9 LUFS; page audio attribution Starly•Kavkaz.",
        "limitations": "ASR is notably poor on this reel (gibberish mid-section); only caption + OCR + visuals reliable there. Real-looking wedding photo and creator credit at 71s observed but not verified. One frame at 0.1s blank - first-second visual hook not clearly observed in sampled keyframes.",
    },
    "DhC6yqxBxLo": {
        "category": "Product showcase / wardrobe guide (3 jeans) + 'Comment link'",
        "hook_type": "Relatable problem + red '?' prop",
        "hook_visual": "Frame 0.10s heavily motion-blurred green/dark; 3.98s AI model (green shirt, black trousers, blank face) holding up blue jeans and a plaid shirt with red hand-drawn '?' near his head.",
        "hook_speech": "Hinglish VO: 'Aapko bhi kabhi kabhi ye pareshani aati hogi ki is shirt pe kaunse colour ki jeans pehni chahiye...'",
        "outfits": [
            "Washed black jeans (No.1) worn with plaid shirt/white tee; label 'washed'",
            "Light blue jeans (No.2) worn with white/grey shirt; '50%' callout; label 'light'",
            "Beige jeans (No.3) with green/olive shirt; label 'Beige'; model pose caption 'Old money 💰'",
            "Presenter/model: green shirt + black trousers; plaid shirt + brown trousers",
        ],
        "fashion_notes": "Textured off-white paper background; one green-shirt AI model + one plaid-shirt/brown-trouser model; jeans shown as isolated product flat-lays with hand-drawn labels; repeated spin/motion-blur transitions; hand-drawn red '?'; end card white placard 'Comment \"link\" 🔗' held by presenter (black shirt/brown trousers). Aimed at jeans-shirt matching; 3 core denim washes: washed black, light blue, beige.",
        "timeline": [
            ("0.0-3.9s", "Motion-blurred green model; then model green shirt holding blue jeans + plaid shirt with red '?'", "VO hook question", "No OCR until 17s", "Hook", "Whip/blur transition"),
            ("5.0-10.3s", "Two models (plaid shirt/brown pants; black shirt) walking; spin blur at 12.9s", "VO continues", "No OCR", "Problem setup", "Cuts 5.0/7.0/8.8/10.0s; spin blur"),
            ("17.5-21.4s", "Washed black jeans flat-lay with 'washed' label; model poses", "VO: No.1 washed black jeans", "OCR: 'wasied' [OCR typo], 'Stylish' (19.8s)", "Jeans 1", "Blur transitions"),
            ("24.2-31.9s", "Light blue jeans flat-lay with 'light' label; model in grey shirt + blue jeans; '50%' highlight at 27.4s", "VO: No.2 light blue jeans", "OCR: 50%", "Jeans 2", "Blur transitions"),
            ("35.9-44.4s", "Beige jeans flat-lay; model in green shirt + beige trousers with 'Old money 💰' label (47.7s); hands covering eyes pose", "VO: No.3 beige jeans", "OCR: Beige, old money $", "Jeans 3", "Blur transitions"),
            ("46.8-56.8s", "Models holding/tugging jeans; presenter black shirt holds white card 'Comment \"link\" 🔗'", "VO: no shirt doesn't match... share with friends", "OCR: Comment \"link\"", "End CTA", "Cuts 47.5/49.2s; end card"),
        ],
        "structure": "Relatable hook with red '?' -> 3 jeans entries (flat-lay + outfit poses) -> presenter placard 'Comment link' + follow. Heavy spin-blur transitions.",
        "cta": "Comment 'link' for links; end-card placard. Caption 'Comment link' appears in title line.",
        "caption_notes": "Hinglish/English hook '3 Jeans Every Man Should Own! 👖🔥 | \"Comment link\"🔗📤' + 3 bullet items + keyword paragraph + 5 hashtags (#jeans #BaggyJeans #manfashion #stylingtips #wearingdiaries).",
        "audience_notes": "4,552 likes / 211 comments. Sample: ~10/12 'Link' replies + emoji; comments align with comment-link CTA.",
        "editing_audio_notes": "29 cuts (5.1/10s); 157.1 WPM; OCR share 0.15; audio speech 100%; loudness -14.8 LUFS; 30fps? not measured; page audio attribution Flipperachi•FA9LA.",
        "limitations": "Base ASR; tail of transcript after ~46.8s garbled/empty (not used for claims); keyframes sampled.",
    },
    "Dg2JeeORkXk": {
        "category": "Seasonal outfit inspiration (New Year party 5 looks)",
        "hook_type": "Occasion question + negative hook ('Ye mat pehenna' -> 5 outfits)",
        "hook_visual": "Frame 0.10s: poster collage of 5 AI male models in party outfits inside a 'HAPPY NEW YEAR' frame; bold text 'YE MAT PEHENNA ❌' over it; 2.4s: '5 OUTFITS' big yellow.",
        "hook_speech": "VO starts 0.0s: 'This New Year's... 5 outfits...' - fast Hinglish.",
        "outfits": [
            "01 House Party: maroon half-zip + white t-shirt + black pants + white sneakers",
            "02 Dinner Date: beige jacket + black t-shirt + black jeans + Chelsea boots",
            "03 Rooftop Party: leather jacket + cream sweater + black jeans + white sneakers",
            "04 Family Dinner: cream sweater + white shirt + cream trousers + brown belt",
            "05 Club Night: white shirt + black tie + black half-zip + black jeans + black boots",
        ],
        "fashion_notes": "Graphic template with different brightly coloured party backgrounds per look (orange, pink, dark blue skyline, green, purple) with bunting, balloons, fireworks; AI model + garment callout cards connected by lines; bold block labels; end collage; inset 'faux leather bhi chalega' / 'matte vs chamkeela' tip cards. Strong graphic-design layer on top of AI model images.",
        "timeline": [
            ("0.0-2.4s", "5-model poster inside 'HAPPY NEW YEAR' frame; 'YE MAT PEHENNA ❌'; then '5 OUTFITS'", "VO hook", "OCR: YE MAT PEHENNA, HAPPY NEWYEAR, 5 OUTFITS", "Negative hook + list title", "Cuts 2.4s"),
            ("3.7-8.5s", "01 HOUSE PARTY orange bg: model maroon half-zip, white tee, black pants; callout cards", "VO describes look 1", "OCR: 01 HOUSE PARTY, MAROON HALF-ZIP, WHITE T-SHIRT, BLACK PANTS, WHITE SNEAKERS", "Look 1", "Cut"),
            ("12.9-18.2s", "02 DINNER DATE: beige jacket, black tee, black jeans, Chelsea boots; background shift", "VO look 2", "OCR: 02 DINNER DATE, BEIGE JACKET, BLACK T-SHIRT, BLACK JEANS, CHELSEA BOOTS", "Look 2", "Cuts 12.9/15.2s"),
            ("19.5-24.2s", "03 ROOFTOP PARTY blue skyline: leather jacket, cream sweater, black jeans, sneakers; 'faux leather bhi chalega'", "VO look 3", "OCR: 03 ROOFTOP PARTY, LEATHER JACKET, CREAM SWEATER, ...", "Look 3", "Cut"),
            ("27.2-32.5s", "04 FAMILY DINNER: cream sweater + white shirt + cream trousers + brown belt; 'old money' label", "VO look 4", "OCR: 04 FAMILY DINNER, CREAM SWEATER, WHITE SHIRT, CREAM TROUSERS", "Look 4", "Cut"),
            ("35.8-43.0s", "05 CLUB NIGHT purple bg: white shirt, black tie, black half-zip, black jeans, black boots; collar tip", "VO look 5", "OCR: 05 CLUB NIGHT, ...", "Look 5", "Cuts 35.8/37.0/40.8s"),
            ("44.1-52.6s", "End collage: models poster, 'COMMENT KARO KAUNSA OUTFIT', 'US DOST KO BHEJO', 'AB BEECH MEIN', 'FOLLOW Wearing Diaries'", "VO: comment + share to friend + follow", "OCR: COMMENT KARO KAUNSA OUTFIT?, US DOST KO BHEJO, AB BEECH MEIN, FOLLOW Wearing Diaries", "CTA / end", "Cuts 44.1/45.4s"),
        ],
        "structure": "Negative hook poster -> 5 occasion looks with callout cards -> engagement end collage (comment + share + follow).",
        "cta": "Comment which outfit; share with a friend; follow Wearing Diaries. Caption has no keyword; hashtags #newyearoutfit #mensfashion #partyoutfit #outfitideas #mensstyle.",
        "caption_notes": "Hinglish hook 'New Year party mein kya pehnoge? ...' + numbered 5 looks with garment lists + keyword paragraph + tip line ('kapde 31 ko nahi, aaj hi pehen kar dekho') + hashtags + 'Follow Wearing Diaries...'",
        "audience_notes": "2,784 likes / 109 comments. Sample: ~10/12 'Link' replies; few comments on look choice; link requests despite caption not telling a keyword explicitly (audience assumes link in comments).",
        "editing_audio_notes": "21 cuts (3.99/10s); 200.3 WPM (fast); OCR text share 0.95; audio speech 97.8% / music 2.2%; loudness -14.2 LUFS; page audio attribution Flipperachi•FA9LA.",
        "limitations": "Base ASR; transcript rough in some English/Hinglish stretches; keyframe sampling (40).",
    },
    "DgxC4Onx5cY": {
        "category": "Seasonal outfit inspiration (New Year party 5 looks - alternate edit)",
        "hook_type": "Countdown/photo hook ('31 December 11:59 PM') + negative example",
        "hook_visual": "Frame 0.10s: AI model in plaid shirt + jeans against firework/party purple-orange background with big '31 DECEMBER' and clock '11:59 PM' corner; 2.9s: photo card 'Happy New Year'.",
        "hook_speech": "Hinglish VO about 31 December photos and year-long photos; asks which look.",
        "outfits": [
            "01 House Party: maroon polo + black trousers + white sneakers",
            "02 Club Night: gold sequin shirt shown as 'BILKUL NAHI!' negative example (reaction) vs satin shirt tip",
            "03 Rooftop Party: cream turtleneck + charcoal overcoat + black jeans + Chelsea boots",
            "04 Family Dinner / Office Party: navy blazer + white t-shirt + grey trousers + brown loafers",
            "05 Show Stopper: velvet blazer + black turtleneck + black trousers + black loafers",
            "End: model in plaid shirt; 'AAKHRI TIP' 31 December calendar '31 KO NAHI'",
        ],
        "fashion_notes": "Different edit of New Year concept with more graphic storytelling: 31 December poster, polaroid photo, yellow diagonal divider, text callout lines to garments; 'HOUSE PARTY / CLUB NIGHT / ROOFTOP PARTY / FAMILY DINNER OR OFFICE PARTY / SHOW STOPPER'; negative example and tip cards; end shot of plaid-shirt model with 'HAR SAAL WAHI CHECK'. Stronger colour blocks pink/purple/blue/yellow.",
        "timeline": [
            ("0.1-4.5s", "Model plaid shirt + jeans; '31 DECEMBER' + 11:59 PM; polaroid 'Happy New Year' at 2.9s; text 'PHOTO SABKI KHICHEGI'", "VO hook", "OCR: 31 DECEMBER, 11:59 PM, PHOTO SABKI KHICHEGI, Happy New Year", "Hook", "Cuts"),
            ("9.2-14.2s", "'YE RAHE new year ke 5 LOOKS' graphic; 'NUMBER 5' silhouette 'DJ SE ZYADA'", "VO promises 5 looks", "OCR: YE RAHE, DJ SE ZYADA, NUMBER 5", "Setup/list promise", "Cuts"),
            ("16.4-22.1s", "01 HOUSE PARTY: maroon polo, black trousers, white sneakers + callout lines", "VO look 1", "OCR: 01 HOUSE PARTY, MAROON POLO, WHITE SNEAKERS, BLACK TROUSERS", "Look 1", "Cut"),
            ("24.3-30.0s", "02 CLUB NIGHT: gold sequin shirt 'BILKUL NAHI!' + satin shirt + 'HALKI SHINE KAAFI HAI'", "VO look 2 + negative tip", "OCR: SATIN SHIRT, 02 CLUB NIGHT, BLACK TROUSERS, CHELSEA BOOTS, BILKUL NAHI, HALKI SHINE", "Look 2", "Cut"),
            ("34.4-37.0s", "03 ROOFTOP PARTY: cream turtleneck + charcoal overcoat + black jeans + Chelsea boots; night skyline", "VO look 3", "OCR: 03 ROOFTOP PARTY, CREAM TURTLENECK, CHARCOAL OVERCOAT, BLACK JEANS, CHELSEA BOOTS", "Look 3", "Cut"),
            ("41.6-48.0s", "04 FAMILY DINNER / OFFICE PARTY: navy blazer + white t-shirt + grey trousers; 'NA ZYADA FORMAL NA CASUAL'", "VO look 4", "OCR: 04 FAMILY DINNER / OFFICE PARTY, NAVY BLAZER, WHITE T-SHIRT, GREY TROUSERS", "Look 4", "Cut"),
            ("52.2-57.7s", "05 SHOW STOPPER: velvet blazer, black turtleneck, black trousers, black loafers; red curtain", "VO look 5", "OCR: 05 SHOW STOPPER, VELVET BLAZER, BLACK TURTLENECK, BLACK TROUSERS, BLACK LOAFERS", "Look 5", "Cut"),
            ("59.2-70.6s", "AAKHRI TIP calendar 'DEC 31 / 31 KO NAHI'; 'COMMENT KARO KAUNSA LOOK PEHNOGE?'; 'US DOST KO BHEJO'; 'HAR SAAL WAHI CHECK'; plaid-shirt model", "VO tips + comment + share + follow", "OCR: AAKHRI TIP, DEC 31, 31 KO NAHI, COMMENT KARO, US DOST KO BHEJO, HAR SAAL WAHI CHECK", "Tip + CTA end", "Cuts 59-69s"),
        ],
        "structure": "Countdown hook -> list promise -> 5 occasion looks (with negative example of gold sequin shirt) -> 'aakhri tip' calendar card -> comment/share/follow. Duplicate concept of Dg2JeeORkXk/Dg36Xx4TAgY but distinct edit/angle.",
        "cta": "Comment which look; send to friend; follow; caption tip + follow line.",
        "caption_notes": "Hinglish hook + 5 numbered looks (same looks as Dg2JeeORkXk? similar: maroon polo/black trousers vs half-zip differences) + keyword paragraph + tip + 5 hashtags.",
        "audience_notes": "1,589 likes / 30 comments (vs 2,784 on the other male New Year edit). Sample: 7/12 'Link' replies, plus 'I'm only 14', request for dark-skintone looks, birthday-look comment; one mention '1st one'. Low comments.",
        "editing_audio_notes": "28 cuts (3.96/10s); 198.5 WPM; OCR text share 0.90; audio speech 100%; loudness -14.1 LUFS; page audio attribution: 'Shashwat Sachdev, Reble, Ranveer Singh... Run Down The City - Monica (From Dhurandhar)'.",
        "limitations": "Base ASR; transcript has garbled Hindi stretches; date posted 10 Dec (before New Year) - seasonal content ahead of occasion.",
    },
    "Dg36Xx4TAgY": {
        "category": "Seasonal outfit inspiration - women's looks experiment",
        "hook_type": "Relatable wardrobe problem ('Almari full hai, phir bhi pehenne ko kuch nahi?')",
        "hook_visual": "Frame 0.10s: illustrated open wooden wardrobe overflowing with colourful women's clothes; top-left 'ALMARI FULL 👗'; pink background with heart bokeh.",
        "hook_speech": "Hinglish VO: 'Almari kapdon se bhari hai, phir bhi mere pehenne ko kuch nahi hai...'",
        "outfits": [
            "01 House Party: wine satin shirt + wide-leg jeans + white sneakers",
            "02 Club Night: black fitted top + sequin skirt + black heels",
            "03 Rooftop Party: sweater dress + camel coat + brown boots",
            "04 Family Dinner: green velvet kurta + matching pants + golden juttis + jhumke",
            "05 Show Stopper: red satin dress + golden heels + golden clutch",
        ],
        "fashion_notes": "Only women's outfit reel in the 18 (on a men's fashion account). Female AI models (some blank faces, one face partially visible/blurred); graphic backgrounds pink/purple/green/gold with bunting, balloons, hearts; callout cards & connecting lines; tip card with 3D sandals; end card 'COMMENT KARO 👇 KAUNSA LOOK PEHNOGI?' and 'LADKO! ... BEHAN'. Posted between two men's New Year reels.",
        "timeline": [
            ("0.1-4.3s", "Wardrobe full of women's clothes; 'ALMARI FULL 👗'; pink heart bokeh", "VO hook", "OCR: ALMARI FULL, PHIR BHI...", "Hook", "Cuts ~4.3s"),
            ("6.8-13.0s", "31 December text; clothing rack; 5 outfits/5 looks title; 'number 5' card; model in maroon satin shirt", "VO promise 5 looks", "OCR: 31 DECEMBER, 5 OUTFITS? (OCR partial), NUMBER...", "Setup", "Cuts"),
            ("16.4-21.0s", "01 HOUSE PARTY: maroon satin shirt + white/light pants model; callout card 'WINE SATIN SHIRT'", "VO look 1", "OCR: 01 HOUSE PARTY, WINE SATIN SHIRT", "Look 1", "Cut"),
            ("22.8-30.0s", "02 CLUB NIGHT: model in blouse + jeans 'COMFORT PEHLE'; sequin multicolour dress flat/3D with sparkles; 'UPAR SE NEECHE GLITTER?'", "VO look 2", "OCR: 02 CLUB NIGHT, RAAT BHAR DANCE, COMFORT PEHLE, UPAR SE NEECHE GLITTER?", "Look 2", "Cuts 22.8/28.8/29.8s"),
            ("34.0-45.0s", "03 ROOFTOP PARTY: model silhouette with sweater dress + camel coat; 'hil gayi' photo card; 04 FAMILY DINNER: velvet kurta + pants + juttis + jhumke callouts + model", "VO looks 3-4", "OCR: 03 ROOFTOP PARTY, SWEATER DRESS, 04 FAMILY DINNER, VELVET KURTA, GOLDEN JUTTIS, MATCHING PANTS, JHUMKE", "Looks 3-4", "Blur transition, blur at 38s"),
            ("50.8-63.0s", "05 SHOW STOPPER: red satin dress model + callouts; 'DRESS BOLD', 'AAKHRI TIP' sandals card 'AAJ SE GHAR MEIN pehen kar chalo'", "VO look 5 + tip", "OCR: 05 SHOW STOPPER, RED SATIN DRESS, DRESS BOLD, AAKHRI TIP", "Look 5 + tip", "Cuts"),
            ("63.0-70.8s", "Comment/share/follow cards: 'COMMENT KARO KAUNSA LOOK PEHNOGI?', 'LADKO! YE REEL BHEJ DO... BEHAN', follow card", "VO ask + share + follow", "OCR: COMMENT KARO KAUNSA LOOK PEHNOGI?, ...", "CTA end", "Cuts 66.8/68.3s"),
        ],
        "structure": "Wardrobe problem hook -> 5 women's occasion looks -> tip card -> comment/share/follow. Same template family as men's New Year reels but re-skinned for women.",
        "cta": "Comment which look; send reel to brother/friend (or sister); follow wearing.diaries. No comment keyword for links; caption has hashtags + 'Follow @wearing.diaries diaries'.",
        "caption_notes": "Long Hinglish+English caption with 5 women's looks + tip + massive keyword paragraph (women's New Year keywords) + 5 hashtags (#NewYearOutfit #NewYearParty #NewYearLook #31stDecember #PartyOutfit).",
        "audience_notes": "456 likes / 3 comments (lowest of the New Year trio). One sampled comment is a joke ('Bhabhi namaste ... Bhaiya ko ab mili'). Engagement much lower than men's New Year edit (2,784 likes); one data point, not proof of audience rejection.",
        "editing_audio_notes": "26 cuts (3.67/10s); 176.8 WPM; OCR text share 0.82; audio speech 100%; page audio attribution 'Original audio'; loudness -14.1 LUFS; 1 suspect? metadata says 1? summary table said 1? it showed Dg36Xx4TAgY model base... earlier table: 1 suspect for Dg36? The table listed DhILy 1, DhJne 1, DhKz 1; Dg36 maybe 0; check report if needed. We won't state suspect unless sure.",
        "limitations": "Base ASR; keyframes sampled; women's formatting/off-niche for a men's fashion account; no audience demographics available.",
    },
    "Dg9o1BGRqKN": {
        "category": "Grooming / styling guide (beard styles by face shape)",
        "hook_type": "Result/benefit promise + negative visual ('Doesn't Look Good')",
        "hook_visual": "Frame 0.10s: cropped male torso in white tee with red X/Doesn't Look Good badge; 6.0s motion-blur red/yellow smear; 9.8s three male beard portrait cards (Oval, Square, Heart/Round faces).",
        "hook_speech": "Hindi VO: 'Sahi beard aapka poora look badal sakta hai... dekho kaunsi beard aapke face par suit karegi'.",
        "outfits": [
            "No full outfits: grooming guide; AI male portraits with different beard styles (light stubble, short boxed beard, corporate beard, Italian beard, goatee, Van Dyke, Balbo)",
            "Presenter: black shirt + brown trousers pointing at camera (end)",
        ],
        "fashion_notes": "Not a fashion outfit reel - grooming styling guide. Dense card-based meme/infographic templates: dark portrait cards with name labels, face-shape chips (Oval, Square, Round, Heart, Diamond, Rectangle, Long), red 'Wrong' X / green 'Looks Great' ✓, reason text, face-shape outlines over beards; cream background between cards. Good example of information-dense 'save' content.",
        "timeline": [
            ("0.1-6.0s", "Torso crop white tee with X badge; motion-blur red/yellow smear", "VO hook", "OCR: Doesn't Look Good", "Hook", "Cut 6.0? blur"),
            ("9.8-15.5s", "Portrait cards for Oval / Square / Heart faces; 'Looks Great' badges; Round Face card with X Wrong", "VO explains light stubble", "OCR: No.1 Light Stubble, face-shape labels, Wrong", "Beard 1-2", "Cuts"),
            ("17.4-24.5s", "Short Boxed Beard / Corporate Beard cards; 'Round Face Wrong', 'Square Face Wrong'", "VO explains", "OCR: No.2 Short Boxed / No.7 Corporate Beard? (OCR noise)", "Beards 2-3", "Cuts"),
            ("26.0-33.0s", "Corporate Beard card 'Wrong for a Long Face'; reason text; portraits", "VO explains", "OCR: Corporate Beard Wrong for a Long Face", "Beard 3", "Cuts"),
            ("35.2-44.0s", "Italian Beard card: 3 portrait cards (Oval/Heart/Diamond looks great), 'About Italian Beard' description, Round Face wrong", "VO explains", "OCR: Italian Beard, About Italian Beard, Round Face Wrong", "Beard 4", "Cuts 37/39.2/40.0s"),
            ("44.0-57.0s", "Goatee Beard card (Round/Square) + Van Dyke cards (Round, Oval, Square; Heart/Diamond Wrong)", "VO explains", "OCR: Goatee Beard, Looks Great, Van Dyke", "Beards 5-6", "Cuts 45.8/46.5/50.8s"),
            ("57.9-69.8s", "Balbo Beard cards (Round/Oval/Square looks great); presenter black shirt/brown trousers pointing at camera", "VO explains + asks face shape/comment", "OCR: Balbo Beard, Looks Great; no end card text", "Beard 7 + close", "Cuts 58/59/63/65s"),
        ],
        "structure": "Hook card -> 7 beard styles with face-shape badges (Wrong / Looks Great) -> presenter pointing at camera (no explicit comment keyword card visible in keyframes; spoken asks comment face shape; caption asks 'Comment your face shape').",
        "cta": "Caption: 'Comment your face shape to find your best beard style!' Spoken asks comment + tells best beard; presenters points at end. No comment-keyword end card.",
        "caption_notes": "English hook + 7 bullet beard styles with face shapes + keyword paragraph + long title paragraph + 5 hashtags (#menbeard #beardtypes #manfashion #StyleTips #outfitideas) with formatting inconsistencies.",
        "audience_notes": "1,469 likes / 59 comments. Sample comments: face shapes (Oval, Diamond, Round, Triangle, Oblong, 'oval and long thin face'), one '🙌'. Useful observable 'audience tells face shape' interaction pattern.",
        "editing_audio_notes": "39 cuts (5.58/10s); 191.1 WPM; OCR text share 0.80 (very text-heavy); audio speech 100%; loudness -14.9 LUFS; page audio attribution Starly•Kavkaz.",
        "limitations": "Base ASR; OCR is a draft and includes noisy labels (some card text misread); visual-only cards not fully captured in sampled keyframes.",
    },
    "DgueIiyzJXj": {
        "category": "Accessory styling guide (watches by outfit/occasion)",
        "hook_type": "List/guide promise ('har outfit ke liye sahi watch')",
        "hook_visual": "Frame 0.10s: blurred dark watch/strap motion; 2.5s: three watches grouped with 'Diver Watch' text; 5.4s: three watches with 'Tonneau Watch' in blue script.",
        "hook_speech": "Hinglish/Hindi VO: watch names + outfits; language detection hi but transcript includes Urdu/Hindi mixed segments.",
        "outfits": [
            "Watch types: Diver, Tonneau, Moonphase, Chronograph, Skeleton, Minimalist, Dress, Pilot/Aviator, Smart Watch",
            "Outfit thumbnails with occasion labels: Smart Casual, Business Formal, Weekend/Outdoor, Resort/Vacation, Modern Formal, Linen Shirt + Linen Pants, Blazer + Turtleneck, Streetwear, Ethnic Fusion, Three-Piece Suit, Turtleneck + Trousers, Overcoat + Sweater + Scarf, etc.",
        ],
        "fashion_notes": "Textured off-white paper background; watch product cutouts grouped 3 per type + illustrated male model outfit thumbnails in rounded white cards with tiny occasion/examples text; label typography playful/script + bold; end frame 16: close-up of a smartwatch screen/app/dark UI with motion blur. Dense information slide format.",
        "timeline": [
            ("0.1-5.4s", "Watch blur -> 3 dive watches 'Diver Watch'; 3 watches 'Tonneau Watch'", "VO names watch types", "OCR: Diver Watch, Tonneau Watch", "Hook", "Cuts"),
            ("5.4-10.1s", "Tonneau watches with outfit-card cluster: Resort/Vacation, Modern Formal, Streetwear, Ethnic Fusion", "VO", "OCR: Tonneau, Resort/Vacation, Linen Shirt + Linen Pants, etc.", "Tonneau + outfits", "Cuts"),
            ("10.1-15.8s", "3 moonphase watches; 'Moonphase Watch'; outfit cards (Business Casual, Smart Casual, Formal/Business, Winter Classic...)", "VO", "OCR: Moonphase Watch, Smart Casual, Business Casual, Winter Classic", "Moonphase", "Cuts"),
            ("15.8-21.0s", "Dress/Minimalist watches; outfit cards (Everyday Casual, Modern Office, Weekend Look, Minimalist, Outfit Combinations)", "VO", "OCR: Dress Watch, Minimalist, Outfit Combinations", "Dress/Minimalist", "Cuts"),
            ("21.0-31.0s", "3 watches blurred -> Chronograph watch trio -> 'Chronograph Watch'; skeleton + minimalist watches with cards", "VO", "OCR: Chronograph Watch, Skeleton, Minimalist Watch, Black Tie, Formal Business, Tuxedo + Bow Tie", "Chronograph/Skeleton", "Cuts"),
            ("31.0-37.6s", "Dress watch trio + outfit cards; Pilot/Aviator watches + 'Outdoor Explorer/Travel Look' cards; smartwatch screen blur at end", "VO names dress/pilot/smartwatch", "OCR: Pilot / Aviator Watch, Dress Watch, Blue Tie...", "Dress/Pilot/Smart", "Cuts"),
            ("37.6-40.4s", "Smartwatch screen close-up with motion blur", "VO sign-off", "OCR: Smart/digital? partial", "Ending", "Cut"),
        ],
        "structure": "Watch-type gallery (9 types) paired with illustrated outfits/occasions -> end on smartwatch screen. No explicit comment-keyword end card; caption is the main CTA (list).",
        "cta": "Caption list of watch types; no keyword CTA/end card observed; comments include 'Link' requests.",
        "caption_notes": "Hinglish hook + 9 watch bullets + keyword paragraph + title/keyword paragraphs + 5 hashtags (#watch #manwatches #style #manfashion #accesories [sic]).",
        "audience_notes": "1,236 likes / 23 comments. Sample: 7 'Link' requests, watch-type question ('What's this watch type?'), AI voiceover how-to question ('Bhai Ai voice over kese karte, please reply'), diver watch question.",
        "editing_audio_notes": "19 cuts (4.7/10s); 180 WPM; OCR text share 0.78 (dense text cards); audio speech 100%; loudness -14.8 LUFS; page audio attribution Eminem 'Without Me (Instrumental)'.",
        "limitations": "Base ASR with mixed-language errors (Urdu/Hindi); OCR card labels partially truncated; not all tiny outfit-detail text readable at contact-sheet scale.",
    },
    "DhUCCkDhMT7": {
        "category": "Grooming/hygiene (pimple) - cross-promotion to @lookwell.diaries",
        "hook_type": "Occasion tension + squirm curiosity ('Kal shaadi hai' + pimple)",
        "hook_visual": "Frame 0.10s: AI model in green hoodie, blank face, touching nose; small pill top-left 'KAL SHAADI HAI 🏠'; 3.0s: 'EK PIMPLE 😨' with red circle around a red spot on nose.",
        "hook_speech": "VO: 'Kal shaadi hai aur aaj hi ke pass ek pimple...' (approximate; ASR rough).",
        "outfits": [
            "Model: sage-green oversized hoodie + watch",
            "Model later: maroon embroidered Nehru-style vest over beige kurta + watch (wedding look)",
            "Woman: light-blue shirt with white cloth under kitchen shot",
            "End: green hoodie man + light-blue shirt woman holding pimple-patch cards",
        ],
        "fashion_notes": "Not a fashion reel; skincare/hygiene explainer using AI models + medical-style cross-section illustrations (skin pore, dead skin, oil, bacteria), red circles/dashed lines, thermometer/danger triangle, on-screen text pills. Cross-promotes sister account @lookwell.diaries at end. Some claims presented as fact ('infection rare but can reach brain') - creator claims, not medically verified by us.",
        "timeline": [
            ("0.1-3.0s", "Model green hoodie touches nose; 'KAL SHAADI HAI 🏠'; 'EK PIMPLE 😨' red circle at 3s", "VO hook", "OCR: KAL SHAADI HAI, EK PIMPLE", "Hook", "Cut ~3.0s"),
            ("6.4-11.0s", "Macro skin close-up of red pimple; fingers squeezing 'THODA SA DABAAV'; skin pore cross-section illustration", "VO", "OCR: THODA SA DABAAV", "Squeeze + anatomy", "Cuts ~6.4/9.4s"),
            ("13.2-21.0s", "Pore illustration with labels; 'PIMPLE = BAND THAILI', 'NEECHE SE BHI PHATI!'; model on bed 'SUBHA UTHE TOH...'", "VO", "OCR: PIMPLE = BAND THAILI, TEL, DEAD SKIN, BACTERIA, NEECHE SE BHI PHATI!, SUBHA UTHE TOH...", "Consequence", "Cuts"),
            ("23.3-31.6s", "Model in maroon vest; 'HAFTON BAAD BHI... KAALA DAAG'; 'TWIST' with nose-lip triangle lines; 'INFECTION BAHUT RARE HAI...'", "VO", "OCR: HAFTON BAAD BHI..., KAALA DAAG, TWIST, NAAK, HONTH, DANGER TRIANGLE, INFECTION BAHUT RARE HAI", "Risk explanation", "Cuts 25/27.9/31.6s"),
            ("37.8-44.8s", "Woman blue shirt holding cloth, '10 MIN', 'GUNGUNA SAAF KAPDA'; model maroon vest 'SOOJAN KAM / DAAG KA KHATRA KAM'; 'PIMPLE PATCH' card", "VO (garbled ASR mid-section)", "OCR: 10 MIN, STEP 1 GUNGUNA SAAF KAPDA, STEP 2: PIMPLE PATCH, ...", "Remedies", "Cuts 37.8/39.8/41.5/43.2s"),
            ("46.3-54.9s", "Model hoodie face with red pimple 'GEHRA + DARD WALA?'; woman holding patch card; 'COMMENT: PATCH' pill", "VO asks comment patch", "OCR: PHOTO MAST!, GEHRA + DARD WALA?, DERMATOLOGIST KO DIKHAO, ACCHA PIMPLE PATCH CHAHIYE?, COMMENT: PATCH, LINK DM MEIN", "CTA", "Cuts"),
            ("58.4-59.7s", "End card: man hoodie + woman blue shirt pointing; 'FOLLOW LookWell Diaries 💗'", "VO follow LookWell Diaries", "OCR: AISI TIPS KE LIYE, FOLLOW LookWell Diaries", "Cross-promo end", "End"),
        ],
        "structure": "Wedding-day pimple hook -> squeezing + anatomy/what happens -> risk claim -> remedies -> 'Comment PATCH' keyword -> follow LookWell Diaries. Matches LookWell sister-account template; published on @wearing.diaries.",
        "cta": "Comment 'PATCH' for link in DM; follow @lookwell.diaries (not wearing.diaries on end card).",
        "caption_notes": "Hinglish hook + curiosity line ('Andar jo hua wo dekh loge...') + 'Comment karo PATCH, link seedha DM mein aayegi' + 5 hashtags (#pimpletips #acne #skincaretips #skincareindia #lookwelldiaries).",
        "audience_notes": "143 likes / 18 comments. Sample: 9/9 sampled comments are 'Patch' - keyword CTA working at low volume. Low likes vs fashion reels.",
        "editing_audio_notes": "18 cuts (3.01/10s); 106.1 WPM; OCR text share 0.82; audio speech 100%; loudness -14.1 LUFS; page did not show AI-content label in logged-out header extraction and music attribution not captured in extract (unknown).",
        "limitations": "ASR base produced long gibberish stretches 28.7-44.5s (not usable) - used OCR/caption/frames instead. Health claims are creator claims; not verified. Not a fashion reel; audience/health topic.",
    },
    "DhRdPAnT896": {
        "category": "Grooming/hygiene (dandruff) - cross-promotion to @lookwell.diaries",
        "hook_type": "Social embarrassment hook ('Kandhe pe barf' flakes at work)",
        "hook_visual": "Frame 0.10s: AI model in black shirt at office desk with laptop, blank face, touching shoulder; pill 'ZAROORI MEETING'; 3.2s: 'KANDHE PE BARF ❄️' with white flakes on shoulder.",
        "hook_speech": "VO: 'Zaroori meeting... kanhe pe barf... sabki nazar wahin...' ASR rough.",
        "outfits": [
            "Man: black shirt + beige/cream trousers + watch (office desk & home)",
            "Woman: olive-green turtleneck + cream trousers",
            "End: couple matching olive/black outfits",
        ],
        "fashion_notes": "Skincare/hygiene explainer: office scene, shoulder flake closeup, scalp follicle illustration, woman sleeping, shampoo bottles (white/teal/blue), hair-washing shot, 'KETOCONAZOLE / ZINC PYRITHIONE / SELENIUM SULFIDE' text card; text-heavy pill labels, red/white/green header bars; cross-promo to @lookwell.diaries. Health claims not verified by us.",
        "timeline": [
            ("0.1-5.5s", "Model black shirt at desk touches shoulder; 'ZAROORI MEETING'; 'KANDHE PE BARF ❄️'", "VO hook", "OCR: ZAROORI MEETING, KANDHE PE BARF", "Hook", "Cuts ~3.2/5.0s"),
            ("7.0-13.7s", "Flake closeup black jacket; 'SABKI NAZAR WAHIN', 'SIR KHUJAO... AUR GIRTA HAI'; follicle illustration with oil/sebum", "VO explains flakes", "OCR: SABKI NAZAR WAHIN, SIR KHUJAO..., ASLI WAJAH, EK FUNGUS", "Problem + cause illustration", "Cuts 7-12s"),
            ("14.9-21.2s", "Scalp/skin illustration labels 'TEL KHAATA HAI', 'BADLE MEIN ACID', 'SKIN KO CHUBHTA HAI'; woman sleeping; 'PURANE CELLS + TEL = GUCCHHE'", "VO explains Malassezia", "OCR: TEL KHAATA HAI, BADLE MEIN ACID, NAYE CELLS TEZI SE, ...", "Cause/mechanism", "Cuts"),
            ("24.2-33.0s", "Fungus full-dinner analogy; 3 shampoo bottles; 'HAL ✓ ANTI-DANDRUFF SHAMPOO', 'KETOCONAZOLE / ZINC PYRITHIONE / SELENIUM SULFIDE'", "VO recommends shampoo ingredients", "OCR: MATLAB FUNGUS KO ... FULL DINNER!, HAL ✓ ANTI-DANDRUFF SHAMPOO, INME SE EK HONA CHAHIYE, KETOCONAZOLE, ZINC PYRITHIONE, SELENIUM SULFIDE", "Solution", "Cuts 25.5/26.8/28.5s"),
            ("33.8-40.8s", "Man washing hair; 'BAALON PE NAHI... SKIN PE'; '5 MIN'; 'HAFTE MEIN 2 BAAR'; woman stop hand 'TEL LAGAYA? 2-3 GHANTE BAAD DHO DO'", "VO usage instructions", "OCR: BAALON PE NAHI, SKIN PE, 5 MIN, HAFTE MEIN 2 BAAR, TEL LAGAYA? 2-3 GHANTE BAAD DHO DO", "Usage/tips", "Cuts"),
            ("42.6-47.2s", "Model black shirt 'KANDHE SAAF ✨'; '1 MAHINE MEIN NA JAAYE? DERMATOLOGIST KO DIKHAO'; woman sitting; 'DANDRUFF MEIN TEL LAGATE THE? COMMENT KARO'", "VO asks comment", "OCR: KANDHE SAAF, 1 MAHINE MEIN NA JAAYE?, DERMATOLOGIST KO DIKHAO, ... COMMENT KARO", "Proof + CTA", "Cuts 42.6-45.9s"),
            ("48.5-54.6s", "Woman olive top holding teal shampoo; 'ACCHA SHAMPOO CHAHIYE? COMMENT: SHAMPOO LINK DM MEIN'; couple end 'FOLLOW LookWell Diaries 💗'", "VO: comment shampoo, follow LookWell Diaries", "OCR: ACCHA SHAMPOO CHAHIYE?, COMMENT:SHAMPOO, LINK DM MEIN, AISI TIPS KE LIYE, FOLLOW LookWell Diaries", "Keyword CTA + cross-promo", "End"),
        ],
        "structure": "Office embarrassment hook -> cause illustration -> fungal mechanism -> ingredient list (shampoo bottles) -> usage tips -> 'Comment SHAMPOO' keyword -> follow LookWell Diaries.",
        "cta": "Comment 'SHAMPOO' for link in DM; follow @lookwell.diaries.",
        "caption_notes": "Hinglish long educational caption with hook + cause (Malassezia) + 6-step 'Kya karna hai' list + disclaimer line (dermatologist if persists) + 'Us dost ko bhejo... Follow karo LookWell Diaries' + huge keyword paragraph + 5 hashtags (#dandruff #dandrufftreatment #scalpcare #haircaretips #antidandruffshampoo).",
        "audience_notes": "222 likes / 53 comments. Sample comments: all 'Shampoo' keyword replies (10/12 in sample; '🙌' one). High comment-to-like ratio vs other hygiene reels (53/222 ~24%).",
        "editing_audio_notes": "18 cuts (3.3/10s); 209.5 WPM; OCR text share 0.93; audio speech 100%; loudness -14.1 LUFS; page did not show AI label/music in header extraction (unknown).",
        "limitations": "Base ASR rough; medical/ingredient claims are creator claims not verified; not fashion; keyframes sampled.",
    },
    "DhMQYbuToBI": {
        "category": "Grooming/hygiene (phone acne) - cross-promotion to @lookwell.diaries",
        "hook_type": "Relatable everyday habit + 'phone ka dosh' reveal",
        "hook_visual": "Frame 0.10s: AI model in navy sweater sitting on bed in morning looking at phone; pill 'SUBAH UTHTE HI'; 2.2s: 'TOILET MEIN BHI'; 3.2s: 'KHAATE HUE BHI' woman with phone.",
        "hook_speech": "VO: 'Subah uthte hi phone... toilet mein bhi phone... khaate hue bhi phone... aur phir call pe wahi phone seedha gaal pe...'",
        "outfits": [
            "Man: navy sweatshirt + grey sweatpants (bed), later maroon/navy sweatshirt",
            "Woman: lavender cardigan + white top / patterned skirt; later green cardigan",
        ],
        "fashion_notes": "Hygiene explainer, not fashion: bedroom/office/toilet scenes, phone bacteria petri-dish illustration, cheek closeup, phone heat graphic, checklist card 'ROZ PHONE WIPE / CALL PE EARPHONE / TOILET MEIN NO PHONE = DAANE KAM'; text-heavy pill overlays with emoji; cross-promo @lookwell.diaries.",
        "timeline": [
            ("0.1-4.5s", "Model on bed with phone 'SUBAH UTHTE HI'; 'TOILET MEIN BHI' man on toilet with phone; 'KHAATE HUE BHI' woman eating with phone", "VO lists habits", "OCR: SUBAH UTHTE HI, TOILET MEIN BHI, KHAATE HUE BHI", "Hook", "Cuts ~2.2/3.2s"),
            ("5.8-10.0s", "Phone on toilet seat; '1 STUDY', 'TOILET SEAT SE 7X ZYADA BACTERIA'", "VO cites study claim", "OCR: 1 STUDY, TOILET SEAT SE 7X ZYADA BACTERIA", "Fact card", "Cut"),
            ("12.0-19.0s", "Cheek closeup with spots + phone; phone screen petri dish with colonies 'ZOOM KARO'; labels TEL, PASINA, MAKEUP, KHAANE KE KAN", "VO explains what's on phone", "OCR: ZOOM KARO, TEL, PASINA, MAKEUP, KHAANE KE KAN", "Phone bacteria", "Cuts"),
            ("22.8-27.5s", "Phone screen/skin illustration 'GARAM PHONE'; 'PORES MEIN BHAR GAYA'", "VO explains heat/sweat", "OCR: GARAM PHONE, PORES MEIN BHAR GAYA", "Mechanism", "Cut"),
            ("28.8-35.5s", "Split skin illustration 'TWIST', 'SAB BACTERIA BURE NAHI', 'ASLI DUSHMAN TEL + GANDAGI KI PARAT'", "VO twists cause", "OCR: TWIST, SAB BACTERIA BURE NAHI, ASLI DUSHMAN, TEL + GANDAGI KI PARAT, PORES BAND", "Twist", "Cut"),
            ("36.4-45.8s", "Phone wiping with cloth; 'HAL SIMPLE', 'ROZ 1 BAAR WIPE KARO'; woman with phone/earbuds 'LAMBI CALL = EARPHONE'; toilet phone; checklist card", "VO gives 3 tips", "OCR: HAL SIMPLE, ROZ 1 BAAR WIPE KARO, LAMBI CALL = EARPHONE, TOILET MEIN PHONE?, ROZ PHONE WIPE, CALL PE EARPHONE, TOILET MEIN NO PHONE, DAANE KAM", "Solutions", "Cuts"),
            ("47.4-55.3s", "Dirty phone screen 'AAKHRI BAAR KAB SAAF KIYA? COMMENT KARO'; 'TAG KARO... JO TOILET MEIN...'; couple end 'FOLLOW LookWell Diaries 💗'", "VO asks comment + tag + follow", "OCR: AAKHRI BAAR KAB SAAF KIYA?, COMMENT KARO, TAG KARO..., AISI TIPS KE LIYE, FOLLOW LookWell Diaries", "CTA + cross-promo", "Cuts"),
        ],
        "structure": "Everyday phone habits hook -> study claim -> phone zoom bacteria -> mechanism -> twist (oil/dirt) -> 3 simple fixes -> comment/tag CTA -> follow LookWell Diaries.",
        "cta": "Comment last phone clean + tag a friend; follow @lookwell.diaries. No dedicated keyword end card; caption has tag-a-friend prompt.",
        "caption_notes": "Hinglish hook + explanation + 3 bullet tips + tag prompt + many keyword paragraphs + 5 hashtags (#phonehygiene #skincare #acnetips #pimples #skincaretips).",
        "audience_notes": "200 likes / 0 comments (at capture). Low engagement vs fashion reels; zero comments despite tag-a-friend CTA - one observation only.",
        "editing_audio_notes": "16 cuts (2.89/10s); 229 WPM (fastest in set); OCR share 0.95; audio speech 100%; loudness -14.1 LUFS; page AI label not observed in header scrape; music attr unknown.",
        "limitations": "Base ASR; keyframes sampled; study claim ('7x') is creator claim unverified; not fashion.",
    },
    "DhJneY2TFzr": {
        "category": "Grooming/hygiene (pillow cover) - cross-promotion to @lookwell.diaries",
        "hook_type": "Question / personal hygiene callout ('Chehra roz dhote ho... lekin takiye ka cover?')",
        "hook_visual": "Frame 0.10s: pink/cream gradient with floating bubbles and text 'chehra roz'; 2.5s: man sleeping on white pillow + woman sleeping on pink pillow ('1 GHANTE 😴').",
        "hook_speech": "VO: 'Chehra roz dhote ho... par pillow cover last time kab badla tha?'",
        "outfits": [
            "Man: beige/cream t-shirt + white towel? loungewear; later beige shirt",
            "Woman: pink/cream top; couple hugging pillows at end",
        ],
        "fashion_notes": "Hygiene explainer: bed/pillow scenes, pillow macro, skin-layer zoom circles, hair/beard oil bottle, makeup pillow, dust mite micrograph, follicle/pore diagram, tips cards ('HAR 7 DIN', 'HAR 2-3 DIN', '1 COVER = 2 RAATEIN', 'TAKIYA 1-2 SAAL MEIN BADLO'), question poll with 3/7 icons; cross-promo @lookwell.diaries.",
        "timeline": [
            ("0.1-5.5s", "Bubble gradient 'chehra roz'; man sleeping on pillow '1 GHANTE'; pillow closeup 'COVER KAB BADLA THA?'", "VO hook", "OCR: chehra roz dhote ho..., 1 GHANTE?, COVER KAB BADLA THA?", "Hook", "Cuts"),
            ("7.2-15.8s", "ZOOM KARKE DEKHO skin zoom on pillow; skin pores/oil illustration 'PASINA', 'TEL', 'DEAD SKIN'", "VO explains what accumulates", "OCR: ZOOM KARKE DEKHO, PASINA, TEL, DEAD SKIN", "Zoom + labels", "Cuts 7.2-14s"),
            ("17.6-24.4s", "Man touching hair with oil bottle 'BOYS: BAAL + DAADHI KA TEL'; woman's pillow 'GIRLS: BACHA HUA MAKEUP'; 'GARAM + NAMI = BACTERIA' microbe visuals", "VO explains sweat/oil/makeup", "OCR: BOYS: BAAL + DAADHI KA TEL, GIRLS: BACHA HUA MAKEUP, GARAM + NAMI", "Causes", "Cuts"),
            ("25.0-33.0s", "Dust mite micrograph 'DUST MITES'; follicle/pore cross-section 'PORES BAND'; skin cell diagram", "VO explains dust mites/pores", "OCR: DUST MITES, PORES BAND", "Mechanism", "Cuts"),
            ("34.4-44.8s", "Woman + man hugging pillow; cards 'NORMAL SKIN HAR 7 DIN', 'OILY SKIN... HAR 2-3 DIN'; 'HACK: 1 COVER = 2 RAATEIN'", "VO gives changing schedule", "OCR: NORMAL SKIN HAR 7 DIN, OILY SKIN • PIMPLES • BAALON MEIN TEL HAR 2-3 DIN, HACK, 1 COVER = 2 RAATEIN, BEECH MEIN PALAT DO", "Frequency guide", "Cuts"),
            ("45.2-52.4s", "Pillow comparison 'PURANA / NAYA'; 'TAKIYA: 1-2 SAAL MEIN BADLO'; question 'KITNE DIN MEIN BADALTE HO? 3 7'; couple pointing; 'COMMENT KARO'", "VO asks how often + comment", "OCR: TAKIYA: 1-2 SAAL MEIN BADLO, KITNE DIN MEIN BADALTE HO?, COMMENT KARO", "CTA", "Cuts"),
            ("52.4-54.1s", "End: couple holding phones? 'AISI TIPS KE LIYE FOLLOW LookWell Diaries 💗'", "VO follow LookWell Diaries", "OCR: FOLLOW LookWell Diaries", "Cross-promo end", "End"),
        ],
        "structure": "Question hook -> what accumulates on pillow -> dust mites/pores -> changing frequency -> hack (flip cover) -> ask comment frequency -> follow LookWell Diaries.",
        "cta": "Comment how often you change cover; follow @lookwell.diaries. No keyword CTA/caption comment prompt? Caption includes 'kitne din mein badalte ho' + comments; zero comments captured despite 362 likes.",
        "caption_notes": "Long Hinglish educational caption: hook + 6 bullet facts (sweat/oil/dead skin, boys/girls, bacteria, dust mites, clogged pores) + 3 checkmark tips (7 days / 2-3 days / flip cover) + 'takiya 1-2 saal' + huge keyword list + 5 hashtags (#skincare #pimples #acnetips #skincaretips #lookwelldiaries).",
        "audience_notes": "362 likes / 0 comments at capture. Low engagement vs fashion reels.",
        "editing_audio_notes": "14 cuts (2.59/10s); 182.3 WPM; OCR text share 0.90; 1 suspect ASR segment; audio speech 97.2% / music 2.8%; loudness -14.1 LUFS; page AI label not observed; music attr unknown.",
        "limitations": "Base ASR; creator health claims unverified; keyframes sampled; off-niche (hygiene).",
    },
}


def fmt_ts(sec: float) -> str:
    m, s = divmod(float(sec), 60)
    return f"{int(m)}:{s:04.1f}"


def load_report(rid: str) -> dict:
    return json.loads((ROOT / "reel_analysis" / rid / "watchreel" / "report.json").read_text(encoding="utf-8"))


def copy_keyframes(rid: str) -> list[str]:
    src_dir = ROOT / "reel_analysis" / rid / "watchreel" / "frames"
    frames = sorted(src_dir.glob("*.jpg"))
    if not frames:
        return []
    picks = sorted({0, len(frames)//4, len(frames)//2, (3*len(frames))//4, len(frames)-1})
    dst_dir = ROOT / "visual_evidence" / "key_frames" / rid
    dst_dir.mkdir(parents=True, exist_ok=True)
    out = []
    for i in picks:
        if 0 <= i < len(frames):
            dst = dst_dir / frames[i].name
            shutil.copyfile(frames[i], dst)
            out.append(str(dst))
    return out


def build_transcript_md(rid: str, v: dict, r: dict) -> str:
    tr = r.get("transcript") or {}
    oc = r.get("ocr") or {}
    au = r.get("audio") or {}
    reel = r.get("reel") or {}
    lines = [
        f"# Transcript — {rid} ({v['url']})",
        "",
        f"- Captured: 2026-12-24 (UTC); engine WatchReel 0.8.1; ASR model: `{v['asr_model']}` on CPU",
        f"- Language: `{v['language']}`; mixed_language: `{v['mixed_language']}`; source: `{v['transcript_source']}`",
        f"- Audio class shares (WatchReel): {json.dumps(au.get('ratios'), ensure_ascii=False)}",
        f"- Loudness: {json.dumps(reel.get('loudness'), ensure_ascii=False)}",
        f"- Raw timestamps: `transcript.srt` in audio_transcripts/{rid}.srt; full evidence: reel_analysis/{rid}/watchreel/report.json",
        "",
        "> ASR transcripts are machine output; misrecognition is possible (Hinglish/Hindi). `[SUSPECT]` = recognizer text flagged as likely non-speech. Do not treat as verbatim quotes.",
        "",
        "## Timestamped speech",
        "",
    ]
    any_speech = False
    for s in tr.get("segments") or []:
        txt = (s.get("text") or "").strip()
        if not txt:
            continue
        any_speech = True
        flag = " **[SUSPECT — do not quote as speech]**" if s.get("suspect") else ""
        lines.append(f"- `{fmt_ts(s.get('start',0))}–{fmt_ts(s.get('end',0))}` {txt}{flag}")
    if not any_speech:
        lines.append("_NO SPEECH DETECTED by WatchReel._")
    if (r.get("warnings") or []):
        lines += ["", "## Warnings", ""] + [f"- {w}" for w in r["warnings"]]
    lines += ["", "## On-screen text (OCR, PP-OCRv5 eslav, draft — verify against frames)", ""]
    items = oc.get("items") or []
    if not items:
        lines.append("_No OCR items._")
    else:
        for it in items:
            txt = (it.get("text") or "").replace("\n", " | ").strip()
            if txt:
                lines.append(f"- `{fmt_ts(it.get('start',0))}–{fmt_ts(it.get('end',0))}` {txt}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ranked_likes = sorted(META.items(), key=lambda kv: -(kv[1].get("likes_at_analysis") or 0))
    rank_likes = {rid: i + 1 for i, (rid, _) in enumerate(ranked_likes)}
    ranked_comments = sorted(META.items(), key=lambda kv: -(kv[1].get("comments_at_analysis") or 0))
    rank_comments = {rid: i + 1 for i, (rid, _) in enumerate(ranked_comments)}

    # 1) transcripts + keyframes
    (ROOT / "audio_transcripts").mkdir(parents=True, exist_ok=True)
    for rid, v in META.items():
        r = load_report(rid)
        (ROOT / "audio_transcripts" / f"{rid}_transcript.md").write_text(build_transcript_md(rid, v, r), encoding="utf-8")
        copy_keyframes(rid)

    # 2) inventory
    inv_path = ROOT / "reel_inventory.csv"
    cols = ["reel_id", "url", "publication_date_utc", "duration_s", "views", "likes", "comments", "content_category",
            "hashtags", "music_attribution_page", "ai_content_label_observed", "asr_model", "transcript_language",
            "cuts_detected", "cuts_per_10s", "speech_wpm", "ocr_text_share", "loudness_lufs", "loop", "collection_status",
            "analysis_status", "contact_sheet", "transcript_srt", "transcript_md", "report_md", "likes_rank_of_18", "comments_rank_of_18"]
    with inv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for rid, v in sorted(META.items(), key=lambda kv: (kv[1].get("upload_date") or "")):
            note = NOTES.get(rid, {})
            ts = v.get("upload_ts_utc")
            dt = datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else (v.get("upload_date") or "")
            w.writerow({
                "reel_id": rid, "url": v["url"], "publication_date_utc": dt, "duration_s": v["duration_s"],
                "views": "UNKNOWN (not publicly visible)", "likes": v["likes_at_analysis"], "comments": v["comments_at_analysis"],
                "content_category": note.get("category", ""), "hashtags": " ".join(v.get("hashtags") or []),
                "music_attribution_page": v.get("audio_attribution_page") or "NOT OBSERVED/UNKNOWN",
                "ai_content_label_observed": v.get("ai_content_label_observed"),
                "asr_model": v.get("asr_model"), "transcript_language": v.get("language"),
                "cuts_detected": v.get("cuts_n"), "cuts_per_10s": v.get("cuts_per_10s"), "speech_wpm": v.get("wpm"),
                "ocr_text_share": v.get("on_screen_text_share"),
                "loudness_lufs": (v.get("loudness") or {}).get("integrated_lufs"),
                "loop": v.get("loops"), "collection_status": "metadata_collected; media downloaded via yt-dlp/WatchReel then deleted after analysis; frames+report kept",
                "analysis_status": "deep_analyzed (WatchReel 0.8.1: 40 keyframes, OCR, ASR, reel metrics; human frame contact-sheet review)",
                "contact_sheet": f"visual_evidence/contact_sheets/{rid}_contact_sheet.jpg",
                "transcript_srt": f"audio_transcripts/{rid}.srt", "transcript_md": f"audio_transcripts/{rid}_transcript.md",
                "report_md": f"reel_analysis/{rid}/REPORT.md",
                "likes_rank_of_18": rank_likes.get(rid), "comments_rank_of_18": rank_comments.get(rid),
            })

    # 3) per-reel REPORT.md
    for rid, v in sorted(META.items(), key=lambda kv: (kv[1].get("upload_date") or "")):
        note = NOTES.get(rid)
        if not note:
            continue
        r = load_report(rid)
        reel = r.get("reel") or {}
        tr = r.get("transcript") or {}
        oc = r.get("ocr") or {}
        lines = []
        lines.append(f"# Reel report — `{rid}`")
        lines.append("")
        lines.append(f"**Source:** {v['url']}  ")
        lines.append(f"**Analyzed:** 2026-12-24 (UTC) · WatchReel 0.8.1 (local CPU) · ASR `{v['asr_model']}` · OCR PP-OCRv5 eslav · 40 keyframes  ")
        lines.append(f"**Contact sheet:** `visual_evidence/contact_sheets/{rid}_contact_sheet.jpg` · **Raw report:** `reel_analysis/{rid}/watchreel/report.md` · **Transcript:** `audio_transcripts/{rid}_transcript.md`")
        lines.append("")
        lines.append("## Reel identification")
        lines.append(f"- **URL:** {v['url']}")
        lines.append(f"- **Publication date (UTC):** {datetime.fromtimestamp(v['upload_ts_utc'], timezone.utc).strftime('%Y-%m-%d %H:%M UTC') if v.get('upload_ts_utc') else v.get('upload_date')} (yt-dlp upload_date: {v.get('upload_date')}; Instagram grid dates can differ by local timezone)")
        lines.append(f"- **Duration:** {v['duration_s']} s")
        lines.append(f"- **Views:** UNKNOWN — not publicly visible on logged-out Instagram; yt-dlp returned no view_count")
        lines.append(f"- **Likes:** {v['likes_at_analysis']:,} (rank #{rank_likes.get(rid)}/18) · **Comments:** {v['comments_at_analysis']:,} (rank #{rank_comments.get(rid)}/18) — counts captured 2026-12-24 and can change")
        lines.append(f"- **Content category (analyst label):** {note['category']}")
        lines.append(f"- **AI content label observed on logged-out reel page:** {'YES' if v.get('ai_content_label_observed') is True else ('NO (not observed in header scrape; absence not confirmed)' if v.get('ai_content_label_observed') is False else 'NOT OBSERVED / UNKNOWN')}")
        lines.append(f"- **Page audio attribution:** {v.get('audio_attribution_page') or 'NOT OBSERVED / UNKNOWN'}")
        lines.append(f"- **Hashtags:** {' '.join(v.get('hashtags') or []) or '(none)'}")
        lines.append("")
        lines.append("## Hook analysis")
        lines.append(f"- **Hook type (analyst):** {note['hook_type']}")
        lines.append(f"- **First frame / first 1–3 s visual:** {note['hook_visual']}")
        lines.append(f"- **Spoken hook (ASR summary):** {note['hook_speech']}")
        first_text = []
        for it in (oc.get("items") or []):
            if (it.get("start") or 0) <= 3.5 and (it.get("text") or "").strip():
                first_text.append(f"`{fmt_ts(it['start'])}` {it['text'].strip()}")
        lines.append(f"- **On-screen text in first 3.5 s (OCR draft):** {'; '.join(first_text) if first_text else 'none read by OCR on sampled frames'}")
        lines.append("")
        lines.append("## Timeline breakdown")
        lines.append("| Timestamp | Visual (observed in keyframes) | Audio | Text (OCR/overlay, draft) | Action | Transition |")
        lines.append("|---|---|---|---|---|---|")
        for row in note["timeline"]:
            lines.append("| " + " | ".join(str(c).replace("|", "/") for c in row) + " |")
        lines.append("")
        lines.append("## Fashion analysis")
        lines.append("**Outfits / pieces observed:**")
        for o in note["outfits"]:
            lines.append(f"- {o}")
        lines.append("")
        lines.append(note["fashion_notes"])
        lines.append("")
        lines.append("## Content structure")
        lines.append(f"- **Hook:** {note['hook_type']}")
        lines.append(f"- **Setup → development → payoff:** {note['structure']}")
        lines.append(f"- **CTA:** {note['cta']}")
        lines.append(f"- **Loop (WatchReel):** loops={v.get('loops')} (first/last frame similarity {v.get('loop_similarity')}); detected cuts={v.get('cuts_n')} ({v.get('cuts_per_10s')}/10s), speech={v.get('wpm')} words/min, pauses={((v.get('pauses') or {}).get('count'))}, OCR text on {(v.get('on_screen_text_share') or 0)*100:.0f}% of keyframes.")
        lines.append("")
        lines.append("## Caption & packaging")
        lines.append(f"- {note['caption_notes']}")
        lines.append(f"- First line: “{v.get('caption_first_line','')}”")
        lines.append("")
        lines.append("## Audience & performance evidence")
        lines.append(f"- Likes {v['likes_at_analysis']:,}, comments {v['comments_at_analysis']:,} at capture (no public views/saves/shares are available). Comment/like ratio ~{((v['comments_at_analysis'] or 0) / max(1, v['likes_at_analysis'] or 1) * 100):.1f}%.")
        lines.append(f"- {note['audience_notes']}")
        kw = v.get("comment_keyword_counts") or {}
        if kw:
            lines.append(f"- Anonymised keyword counts in yt-dlp comment sample ({v.get('comments_sample_n')} of {v['comments_at_analysis']} comments): {kw}")
        lines.append("- None of this proves purchase intent or sales.")
        lines.append("")
        lines.append("## Editing & audio observations (WatchReel measurements)")
        lines.append(f"- {note['editing_audio_notes']}")
        lines.append(f"- Detected cuts: {v.get('cuts_n')} ({v.get('cuts_per_10s')}/10s); WPM {v.get('wpm')}; OCR spans {v.get('ocr_spans')}; audio ratios {json.dumps(v.get('audio_ratios'), ensure_ascii=False)}; loudness {json.dumps(v.get('loudness'), ensure_ascii=False)}")
        lines.append(f"- ASR warnings/suspect: {v.get('has_speech_suspect_segments')} suspect segment(s); transcript source `{v.get('transcript_source')}` model `{v.get('asr_model')}` language `{v.get('language')}`.")
        lines.append("")
        lines.append("## Evidence & limitations")
        lines.append(f"- {note['limitations']}")
        lines.append("- Tool limitations: WatchReel inspects sampled keyframes (40) + local ASR + OCR + scene-change/audio metrics; it does not listen semantically or identify music by ear. We did not audibly listen to the reel; audio statements rely on machine classification, loudness and transcript. OCR is a draft and can misread text. Views/saves/shares are not public.")
        lines.append(f"- Evidence files: `reel_analysis/{rid}/watchreel/frames/` (40 frames), `visual_evidence/key_frames/{rid}/`, `visual_evidence/contact_sheets/{rid}_contact_sheet.jpg`, `audio_transcripts/{rid}.srt`, `audio_transcripts/{rid}_transcript.md`, `data/reel_metadata.json`.")
        lines.append("")
        (ROOT / "reel_analysis" / rid / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")
        # remove stale tiny duplicate if present
    print("built", len(META), "reel reports; inventory at", inv_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
