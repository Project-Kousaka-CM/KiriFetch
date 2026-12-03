"""Integrate owner-supplied transparent art and remove Saori's scene background.

Uses conventional OpenCV GrabCut with a hand-traced silhouette initialization;
no learned or generative segmentation. Source PNGs in owner_art_selections are
kept unchanged. The source illustration and coordinates are retained for repeatability.
"""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OWNER = ROOT / 'owner_art_selections'
OUT = ROOT / 'app/src/main/res/drawable-nodpi'
WORK = ROOT / '.artwork/cutout-work'
WORK.mkdir(exist_ok=True)

# Saori silhouette follows the dark ink boundary in owner_art_selections/saori.png.
# The visible frame crops her lower torso; that crop is retained as authored.
SAORI_POLYGON = [
 (160,217),(159,177),(164,143),(177,111),(204,82),(237,61),(278,45),
 (319,36),(358,34),(397,39),(433,52),(465,71),(492,97),(514,131),
 (529,170),(536,214),(537,265),(542,312),(553,357),(566,400),(584,440),(606,474),
 (620,500),(629,523),(632,539),(624,555),(610,574),(626,592),(635,616),(633,651),
 (620,680),(603,699),(587,707),(578,736),(566,772),(550,795),(537,805),
 (519,798),(501,819),(486,846),(475,880),(463,919),(169,919),(130,920),
 (97,920),(76,915),(62,906),(62,891),(72,857),(84,816),(96,772),(108,725),
 (120,679),(132,628),(143,578),(151,531),(159,483),(166,432),(172,381),
 (178,332),(186,286),(179,252)
]

def normalize_transparent_png(name):
    im = Image.open(OWNER / f'{name}.png').convert('RGBA')
    alpha = im.getchannel('A')
    bbox = alpha.getbbox()
    im = im.crop(bbox)
    # A shared portrait canvas keeps identical ImageView framing while leaving
    # all transparent source pixels transparent and retaining the full figure.
    h = 1020
    w = round(im.width * h / im.height)
    if w > 820:
        h, w = round(h * 820 / w), 820
    im = im.resize((w, h), Image.Resampling.LANCZOS)
    canvas = Image.new('RGBA', (900, 1200), (0,0,0,0))
    canvas.alpha_composite(im, ((900-w)//2, (1200-h)//2))
    canvas.save(OUT / f'{name}.png', optimize=True)

def remove_saori_background():
    path = OWNER / 'saori.png'
    rgb = np.array(Image.open(path).convert('RGB'))
    h,w = rgb.shape[:2]
    contour = np.zeros((h,w), dtype=np.uint8)
    cv2.fillPoly(contour, [np.array(SAORI_POLYGON, dtype=np.int32)], 1)
    # Seed the interior as foreground and the exterior as definite background.
    # A narrow interior band stays probable for GrabCut edge refinement.
    mask = np.where(contour != 0, cv2.GC_PR_FGD, cv2.GC_BGD).astype(np.uint8)
    inner = cv2.erode(contour, np.ones((11,11), np.uint8), iterations=1)
    mask[inner != 0] = cv2.GC_FGD
    bg_model = np.zeros((1,65), np.float64)
    fg_model = np.zeros((1,65), np.float64)
    cv2.grabCut(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), mask, None,
                bg_model, fg_model, 8, cv2.GC_INIT_WITH_MASK)
    alpha = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD),255,0).astype(np.uint8)
    # Keep only the largest foreground component. The subject is one connected
    # figure; this removes any tiny background islands classified as foreground.
    n, labels, stats, _ = cv2.connectedComponentsWithStats((alpha > 0).astype(np.uint8), 8)
    if n > 1:
        largest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        alpha = np.where(labels == largest, 255, 0).astype(np.uint8)
    # Remove low-saturation mint and sand background pixels that remain connected
    # to the source perimeter. The hue interval excludes her warm skin and violet
    # clothing; connectivity preserves the green iris and enclosed image details.
    hsv = cv2.cvtColor(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2HSV)
    hue, sat, val = cv2.split(hsv)
    backdrop = ((hue >= 20) & (hue <= 100) & (sat <= 125) & (val >= 95)).astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(backdrop, 8)
    exterior = set(np.unique(labels[0,:])) | set(np.unique(labels[-1,:])) | set(np.unique(labels[:,0])) | set(np.unique(labels[:,-1]))
    for label in exterior:
        if label:
            alpha[labels == label] = 0
    # Clear the two enclosed wedges of room background: between the viewer-left
    # hair lock and raised hand, and immediately beyond the viewer-right hair.
    # Coordinates are traced only over visible background pixels in this source.
    holes = np.zeros((h,w), dtype=np.uint8)
    cv2.fillPoly(holes, [np.array([(174,260),(181,270),(183,289),(180,310),
                 (176,333),(170,350),(165,342),(168,317),(166,291)], np.int32)], 1)
    alpha[holes != 0] = 0
    Image.fromarray(alpha).save(WORK / 'saori-source-alpha.png')
    # Light feathering antialiases the cut while retaining fine hair and glasses.
    alpha_img = Image.fromarray(alpha, 'L').filter(ImageFilter.GaussianBlur(0.45))
    rgba = Image.fromarray(rgb, 'RGB').convert('RGBA')
    rgba.putalpha(alpha_img)
    bbox = alpha_img.getbbox()
    rgba = rgba.crop(bbox)
    target_h = 1020
    target_w = round(rgba.width * target_h / rgba.height)
    if target_w > 820:
        target_h, target_w = round(target_h * 820 / target_w), 820
    rgba = rgba.resize((target_w,target_h), Image.Resampling.LANCZOS)
    canvas = Image.new('RGBA',(900,1200),(0,0,0,0))
    canvas.alpha_composite(rgba,((900-target_w)//2,(1200-target_h)//2))
    canvas.save(OUT/'saori.png', optimize=True)
    # Diagnostic image, composite on the exact hero panel gradient from MainActivity.
    bg = np.zeros((1200,900,3), dtype=np.uint8)
    c0=np.array([0x44,0x30,0x23],dtype=np.float32)
    c1=np.array([0x24,0x21,0x1f],dtype=np.float32)
    yy,xx=np.mgrid[0:1200,0:900]
    t=np.clip((xx/899+yy/1199)/2,0,1)[...,None]
    bg[:]=np.uint8(c0*(1-t)+c1*t)
    fg=np.array(canvas).astype(np.float32)
    a=fg[:,:,3:4]/255.0
    composite=(fg[:,:,:3]*a+bg*(1-a)).clip(0,255).astype(np.uint8)
    Image.fromarray(composite).save(WORK/'saori-on-ui.jpg',quality=94)

if __name__ == '__main__':
    normalize_transparent_png('kirino')
    normalize_transparent_png('kuroneko')
    remove_saori_background()
