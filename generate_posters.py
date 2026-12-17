from PIL import Image, ImageDraw, ImageFont
import os
import math

os.makedirs('thumbnails', exist_ok=True)

# Colors matching the editorial palette
BG_DARK = (18, 17, 14)
CRIMSON = (140, 29, 47)
TEAL = (19, 138, 107)
RUST = (187, 63, 14)
PAPER = (225, 221, 211)
PAPER_MUTED = (160, 155, 142)
PAPER_DIM = (100, 95, 85)
GOLD = (212, 163, 89)

W, H = 720, 1280

windir = os.environ.get('WINDIR', 'C:/Windows')
font_bold_path = os.path.join(windir, 'Fonts', 'arialbd.ttf')
font_mono_path = os.path.join(windir, 'Fonts', 'consolab.ttf')

font_badge = ImageFont.truetype(font_mono_path, 20)
font_tc = ImageFont.truetype(font_mono_path, 20)
font_micro = ImageFont.truetype(font_mono_path, 18)
font_title = ImageFont.truetype(font_bold_path, 42)
font_sub = ImageFont.truetype(font_mono_path, 20)
font_foot = ImageFont.truetype(font_mono_path, 16)
font_pill = ImageFont.truetype(font_bold_path, 18)

configs = [
    {
        'key': 'speed_ramping',
        'num': '01',
        'badge': '01 // SPEED RAMPING',
        'badge_color': CRIMSON,
        'title': 'SPEED RAMPING',
        'sub': 'VELOCITY CURVES & DYNAMIC PACING',
        'metric': 'FRAME-ACCURATE FLOW',
        'tc': '00:00:18:14',
        'type': 'curve'
    },
    {
        'key': 'subtitles',
        'num': '02',
        'badge': '02 // KINETIC SUBTITLES',
        'badge_color': RUST,
        'title': 'KINETIC SUBTITLES',
        'sub': 'WORD-BY-WORD HOOK CAPTIONS',
        'metric': 'ZERO DEAD FRAMES',
        'tc': '00:00:24:08',
        'type': 'captions'
    },
    {
        'key': 'color_grading',
        'num': '03',
        'badge': '03 // COLOR GRADING',
        'badge_color': TEAL,
        'title': 'COLOR GRADING',
        'sub': 'LOG TO COMMERCIAL REC.709',
        'metric': 'FILM EMULATION GRADE',
        'tc': '00:00:28:19',
        'type': 'grade'
    },
    {
        'key': 'storytelling',
        'num': '04',
        'badge': '04 // STORYTELLING',
        'badge_color': GOLD,
        'title': 'STORYTELLING',
        'sub': 'THREE-ACT TENSION & NARRATIVE',
        'metric': 'EMOTIONAL HOOK & ARC',
        'tc': '00:00:32:04',
        'type': 'story'
    }
]

for cfg in configs:
    im = Image.new('RGB', (W, H), BG_DARK)
    draw = ImageDraw.Draw(im)
    
    # Outer film gate border
    draw.rectangle([24, 24, W-25, H-25], outline=(50, 46, 38), width=2)
    draw.rectangle([34, 34, W-35, H-35], outline=(32, 29, 24), width=1)
    
    # Corner registration crosshairs
    for cx_c, cy_c in [(44, 44), (W-45, 44), (44, H-45), (W-45, H-45)]:
        draw.line([cx_c-14, cy_c, cx_c+14, cy_c], fill=PAPER_MUTED, width=2)
        draw.line([cx_c, cy_c-14, cx_c, cy_c+14], fill=PAPER_MUTED, width=2)
        
    # Top header bar
    draw.rectangle([54, 54, W-55, 120], fill=(28, 26, 22))
    draw.rectangle([54, 54, W-55, 120], outline=(60, 54, 44), width=1)
    
    # Status light
    draw.ellipse([72, 79, 90, 97], fill=cfg['badge_color'])
    
    # Badge text
    draw.text((106, 76), cfg['badge'], font=font_badge, fill=PAPER)
    draw.text((W-210, 76), cfg['tc'], font=font_tc, fill=PAPER_MUTED)
    
    # Center visual micro graphic
    cx, cy = W // 2, H // 2 - 40
    
    # Circular lens frame
    draw.ellipse([cx-200, cy-200, cx+200, cy+200], outline=(48, 44, 36), width=2)
    draw.ellipse([cx-240, cy-240, cx+240, cy+240], outline=(32, 29, 24), width=1)
    
    # Subtle radial ticks around lens
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        x1 = cx + int(190 * math.cos(rad))
        y1 = cy + int(190 * math.sin(rad))
        x2 = cx + int(200 * math.cos(rad))
        y2 = cy + int(200 * math.sin(rad))
        draw.line([x1, y1, x2, y2], fill=(65, 60, 50), width=1)
    
    if cfg['type'] == 'curve':
        # Speed ramp curve
        pts = [(cx-150, cy+70), (cx-70, cy+60), (cx-10, cy-110), (cx+50, cy+80), (cx+150, cy-50)]
        for i in range(len(pts)-1):
            draw.line([pts[i], pts[i+1]], fill=CRIMSON, width=6)
        for p in pts:
            draw.ellipse([p[0]-8, p[1]-8, p[0]+8, p[1]+8], fill=PAPER)
        draw.text((cx-25, cy-150), '400%', font=font_micro, fill=CRIMSON)
        draw.text((cx-145, cy+85), '100%', font=font_micro, fill=PAPER_MUTED)
        draw.text((cx+125, cy-35), '25%', font=font_micro, fill=PAPER_MUTED)
        
    elif cfg['type'] == 'captions':
        # Subtitle caption pill
        draw.rounded_rectangle([cx-180, cy-60, cx+180, cy+60], radius=16, fill=(35, 32, 26), outline=RUST, width=2)
        draw.text((cx-150, cy-28), 'HOOK THEM IN FRAME ONE', font=font_badge, fill=PAPER)
        draw.rectangle([cx-150, cy+18, cx+20, cy+22], fill=RUST)
        draw.text((cx-150, cy+28), 'ACTIVE KARAOKE HIGHLIGHT', font=font_micro, fill=RUST)
        
    elif cfg['type'] == 'grade':
        # Color grade split
        draw.rectangle([cx-160, cy-100, cx, cy+100], fill=(28, 32, 30))
        draw.rectangle([cx, cy-100, cx+160, cy+100], fill=(55, 38, 25))
        draw.line([cx, cy-115, cx, cy+115], fill=TEAL, width=3)
        draw.text((cx-140, cy+115), 'LOG FLAT', font=font_micro, fill=PAPER_MUTED)
        draw.text((cx+20, cy+115), 'REC.709 GRADE', font=font_micro, fill=TEAL)
        
    elif cfg['type'] == 'story':
        # Three act mountain arc
        draw.polygon([(cx-150, cy+70), (cx-50, cy+15), (cx, cy+40), (cx+70, cy-100), (cx+150, cy+70)], outline=GOLD, width=4)
        draw.text((cx-140, cy+85), 'SETUP', font=font_micro, fill=PAPER_MUTED)
        draw.text((cx-25, cy+85), 'CONFLICT', font=font_micro, fill=PAPER_MUTED)
        draw.text((cx+75, cy+85), 'PAYOFF', font=font_micro, fill=GOLD)

    # Large Center Play button
    draw.ellipse([cx-52, cy-52, cx+52, cy+52], fill=cfg['badge_color'])
    draw.polygon([(cx-16, cy-25), (cx-16, cy+25), (cx+26, cy)], fill=(255, 255, 255))
    
    # Bottom information block
    draw.rectangle([54, H-290, W-55, H-54], fill=(24, 22, 18))
    draw.rectangle([54, H-290, W-55, H-54], outline=(55, 50, 42), width=1)
    
    # Metric tag pill
    m_bbox = font_pill.getbbox(cfg['metric'])
    m_w = m_bbox[2] - m_bbox[0] + 32
    draw.rounded_rectangle([74, H-270, 74 + m_w, H-230], radius=8, fill=cfg['badge_color'])
    draw.text((90, H-258), cfg['metric'], font=font_pill, fill=(255, 255, 255))
    
    # Main project title
    draw.text((74, H-215), cfg['title'], font=font_title, fill=PAPER)
    draw.text((74, H-155), cfg['sub'], font=font_sub, fill=PAPER_MUTED)
    draw.text((74, H-105), 'ROHIT RAJPUT // 9:16 MASTER SHOWCASE', font=font_foot, fill=PAPER_DIM)

    out_file = f"thumbnails/poster_{cfg['key']}.jpg"
    im.save(out_file, quality=94)
    print(f"Generated upgraded poster {out_file}")

# Widescreen 16:9 Posters
W_WIDE, H_WIDE = 1280, 720

wide_configs = [
    {
        'key': 'speed_ramp_widescreen',
        'badge': '05 // WIDESCREEN SPEED RAMP',
        'badge_color': CRIMSON,
        'tc': '00:00:30:00',
        'metric': '16:9 WIDESCREEN FLOW',
        'title': 'AERIAL SPEED RAMPING',
        'sub': 'CINEMATIC VELOCITY & TIME REMAPPING',
        'type': 'wide_ramp'
    },
    {
        'key': 'varanasi_widescreen',
        'badge': '06 // VARANASI COLOR & STORY',
        'badge_color': TEAL,
        'tc': '00:00:30:00',
        'metric': '16:9 TEAL & ORANGE GRADE',
        'title': 'VARANASI CINEMATIC CUT',
        'sub': 'COLOR GRADING, ATMOSPHERE & TRAVEL PACING',
        'type': 'wide_grade'
    },
    {
        'key': 'motion_showreel',
        'badge': '07 // MOTION GRAPHICS REEL',
        'badge_color': RUST,
        'tc': '00:00:20:00',
        'metric': '60FPS KINETIC SHOWREEL',
        'title': 'MOTION GRAPHICS & SKILLS',
        'sub': '3D PERSPECTIVE GRIDS & KINETIC TYPOGRAPHY',
        'type': 'wide_motion'
    }
]

for cfg in wide_configs:
    im_w = Image.new('RGB', (W_WIDE, H_WIDE), BG_DARK)
    draw_w = ImageDraw.Draw(im_w)

    # Outer film gate border
    draw_w.rectangle([24, 24, W_WIDE-25, H_WIDE-25], outline=(50, 46, 38), width=2)
    draw_w.rectangle([34, 34, W_WIDE-35, H_WIDE-35], outline=(32, 29, 24), width=1)

    # Corner registration crosshairs
    for cx_c, cy_c in [(44, 44), (W_WIDE-45, 44), (44, H_WIDE-45), (W_WIDE-45, H_WIDE-45)]:
        draw_w.line([cx_c-14, cy_c, cx_c+14, cy_c], fill=PAPER_MUTED, width=2)
        draw_w.line([cx_c, cy_c-14, cx_c, cy_c+14], fill=PAPER_MUTED, width=2)

    # Top header bar
    draw_w.rectangle([54, 48, W_WIDE-55, 108], fill=(28, 26, 22))
    draw_w.rectangle([54, 48, W_WIDE-55, 108], outline=(60, 54, 44), width=1)
    draw_w.ellipse([72, 69, 90, 87], fill=cfg['badge_color'])
    draw_w.text((106, 67), cfg['badge'], font=font_badge, fill=PAPER)
    draw_w.text((W_WIDE-210, 67), cfg['tc'], font=font_tc, fill=PAPER_MUTED)

    # Center visual micro graphic
    cx_w, cy_w = W_WIDE // 2, 308

    # Widescreen frame guide brackets
    for dx, dy, sx, sy in [(-340, -145, 1, 1), (340, -145, -1, 1), (-340, 145, 1, -1), (340, 145, -1, -1)]:
        bx, by = cx_w + dx, cy_w + dy
        draw_w.line([bx, by, bx + sx * 40, by], fill=(70, 64, 54), width=2)
        draw_w.line([bx, by, bx, by + sy * 40], fill=(70, 64, 54), width=2)

    # Circular lens frame
    draw_w.ellipse([cx_w-148, cy_w-148, cx_w+148, cy_w+148], outline=(48, 44, 36), width=2)
    draw_w.ellipse([cx_w-178, cy_w-178, cx_w+178, cy_w+178], outline=(32, 29, 24), width=1)
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        x1 = cx_w + int(140 * math.cos(rad))
        y1 = cy_w + int(140 * math.sin(rad))
        x2 = cx_w + int(148 * math.cos(rad))
        y2 = cy_w + int(148 * math.sin(rad))
        draw_w.line([x1, y1, x2, y2], fill=(65, 60, 50), width=1)

    if cfg['type'] == 'wide_ramp':
        horizon_pts = [
            (cx_w-280, cy_w+95), (cx_w-190, cy_w+45), (cx_w-110, cy_w+72),
            (cx_w-20, cy_w+28), (cx_w+60, cy_w+62), (cx_w+165, cy_w+18),
            (cx_w+280, cy_w+95)
        ]
        draw_w.line(horizon_pts, fill=(58, 52, 44), width=2)

        pts_w = [
            (cx_w-260, cy_w+55), (cx_w-140, cy_w+48), (cx_w-40, cy_w-92),
            (cx_w+65, cy_w+68), (cx_w+170, cy_w-58), (cx_w+260, cy_w+10)
        ]
        for i in range(len(pts_w)-1):
            draw_w.line([pts_w[i], pts_w[i+1]], fill=CRIMSON, width=5)
        for p in pts_w:
            draw_w.ellipse([p[0]-7, p[1]-7, p[0]+7, p[1]+7], fill=PAPER)

        draw_w.text((cx_w-58, cy_w-128), '400% RAMP', font=font_micro, fill=CRIMSON)
        draw_w.text((cx_w-270, cy_w+72), '100%', font=font_micro, fill=PAPER_MUTED)
        draw_w.text((cx_w+228, cy_w+24), '25%', font=font_micro, fill=PAPER_MUTED)

    elif cfg['type'] == 'wide_grade':
        # Split Teal & Terracotta LUT frame + ghat skyline silhouette
        draw_w.rectangle([cx_w-250, cy_w-90, cx_w, cy_w+90], fill=(20, 42, 44))
        draw_w.rectangle([cx_w, cy_w-90, cx_w+250, cy_w+90], fill=(64, 34, 24))
        draw_w.rectangle([cx_w-250, cy_w-90, cx_w+250, cy_w+90], outline=(62, 56, 46), width=1)
        draw_w.line([cx_w, cy_w-108, cx_w, cy_w+108], fill=TEAL, width=3)

        # Stylized ghat steps & temple spire silhouette
        ghat_pts = [
            (cx_w-230, cy_w+75), (cx_w-150, cy_w+75), (cx_w-150, cy_w+45),
            (cx_w-95, cy_w+45), (cx_w-95, cy_w+15), (cx_w-70, cy_w-38),
            (cx_w-45, cy_w+15), (cx_w+45, cy_w+15), (cx_w+45, cy_w+45),
            (cx_w+120, cy_w+45), (cx_w+120, cy_w+68), (cx_w+230, cy_w+68)
        ]
        draw_w.line(ghat_pts, fill=PAPER_DIM, width=2)

        draw_w.text((cx_w-230, cy_w+104), 'TEAL SHADOWS', font=font_micro, fill=TEAL)
        draw_w.text((cx_w+46, cy_w+104), 'WARM TERRACOTTA', font=font_micro, fill=RUST)

    elif cfg['type'] == 'wide_motion':
        # 3D perspective floor grid receding toward horizon
        horizon_y = cy_w + 34
        for step in range(-5, 6):
            bx = cx_w + step * 72
            tx = cx_w + step * 24
            draw_w.line([(tx, horizon_y), (bx, cy_w + 130)], fill=(58, 68, 92), width=1)
        for gy in [horizon_y, cy_w + 52, cy_w + 74, cy_w + 100, cy_w + 130]:
            draw_w.line([(cx_w - 300, gy), (cx_w + 300, gy)], fill=(58, 68, 92), width=1)

        # Kinetic typography bounding box & handles above play button
        draw_w.rectangle([cx_w - 165, cy_w - 138, cx_w + 165, cy_w - 58], outline=RUST, width=2)
        for hx, hy in [(cx_w - 165, cy_w - 138), (cx_w + 165, cy_w - 138), (cx_w - 165, cy_w - 58), (cx_w + 165, cy_w - 58)]:
            draw_w.rectangle([hx - 5, hy - 5, hx + 5, hy + 5], fill=PAPER, outline=RUST, width=1)
        draw_w.text((cx_w - 115, cy_w - 126), 'MOTION', font=ImageFont.truetype(font_bold_path, 56), fill=PAPER)
        draw_w.text((cx_w - 163, cy_w - 162), '3D GRID // 60FPS', font=font_micro, fill=RUST)

    # Center Play button
    draw_w.ellipse([cx_w-46, cy_w-46, cx_w+46, cy_w+46], fill=cfg['badge_color'])
    draw_w.polygon([(cx_w-14, cy_w-22), (cx_w-14, cy_w+22), (cx_w+23, cy_w)], fill=(255, 255, 255))

    # Bottom information block
    draw_w.rectangle([54, H_WIDE-200, W_WIDE-55, H_WIDE-48], fill=(24, 22, 18))
    draw_w.rectangle([54, H_WIDE-200, W_WIDE-55, H_WIDE-48], outline=(55, 50, 42), width=1)

    m_bbox_w = font_pill.getbbox(cfg['metric'])
    m_w_wide = m_bbox_w[2] - m_bbox_w[0] + 32
    draw_w.rounded_rectangle([74, H_WIDE-182, 74 + m_w_wide, H_WIDE-144], radius=8, fill=cfg['badge_color'])
    draw_w.text((90, H_WIDE-171), cfg['metric'], font=font_pill, fill=(255, 255, 255))

    draw_w.text((74, H_WIDE-128), cfg['title'], font=font_title, fill=PAPER)
    draw_w.text((74, H_WIDE-78), cfg['sub'], font=font_sub, fill=PAPER_MUTED)
    draw_w.text((W_WIDE-455, H_WIDE-76), 'ROHIT RAJPUT // 16:9 MASTER SHOWCASE', font=font_foot, fill=PAPER_DIM)

    out_wide = f"thumbnails/poster_{cfg['key']}.jpg"
    im_w.save(out_wide, quality=94)
    print(f"Generated widescreen poster {out_wide}")
