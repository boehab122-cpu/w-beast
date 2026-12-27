# word -> model. First match wins. '=' in front: case matters.
D=[l.rsplit(' :: ',1) for l in r'''
strep\. ?pneumo|pneumococc|diplococ :: diplo
h\. ?influ|haemophilus :: haemo
coxiel|q fever :: coxi
air.fluid :: A.cavfl
myxomatous :: H.mvp
peptic|gastric ulc|duodenal ulc :: stom.u
prerenal :: R.low
wbc cast :: R.castw
rbc cast :: R.castr
fatty cast :: R.castf
ct / mr|mr ang|mr aort :: X.ct
cta\b :: X.ct
cold clammy|cold sweat|cold limb|cold hand|cold extrem|cold skin :: F.handc
expos(?:ure|ed) to cold|cold air|cold weather :: ice
collapsing :: F.carot
st depres|st ↓ :: E.std
st elev|st ↑ :: E.ste
long pr\b|pr prolong|pr > :: E.pr1
wide qrs :: E.wide
restrictive cmp|restrictive card :: H.rcm
retinal artery|retinal arteries|pupils :: eye.r
air embol :: bubble
blood leak|exsanguin|bleed(?:s|ing)? out :: drops
power fail :: bolt+no
anxi|psycholog|panic|depression :: F.anx
no (?:los|warn|symptom|loss)|asymptomatic|silent$|no symptoms|symptom-free :: F.happy
tension pneumo|tension ptx|^tension\b|mediastinal shift :: A.tension
hydropneumo|pyopneumo|pyo- / hemo :: X.hydrop
surgical emphysema :: A.ptx
pneumothorax|visceral pleural line :: A.ptx
hemothorax :: A.hemo
chylothorax|chyle|milky :: A.chyl
broncho?pleural fistula|fistula \(b :: A.fist
av fistula|arteriovenous fistula|radial artery :: R.avf
intercostal tube|chest tube|water seal :: A.ctube
needle decomp|needle first|needle now|^needle$ :: A.needle
pleurodesis :: A.pleurod
pleuropneumonectomy|lobectomy|pneumonectomy|resection :: A.resect
volume.reduction|lvrs|bullectomy|giant bulla :: A.lvrs
bronchoscopic valve|valves, coils|endobronchial :: A.valve1
bronchoscop|remove.* foreign body|aspirate secret|site of bleeding :: A.scope
therapeutic aspiration|pleural aspiration|thoracentesis|aspiration to relieve|tap for dysp|after tapping|aspirate\b|aspiration \+ biopsy :: A.tap
bronchial artery emb|bronchial arteries :: A.bleed
massive hemoptysis|lung hemorrhage :: A.bleed
hemoptysis|blood-stained sputum|blood-streaked|blood-tinged :: F.hemop
abpa|aspergill|fungus ball :: A.fungus
brain abscess|abscess.*brain :: brain.p
renal / perinephric|perinephric abs :: R.rabs
abscess and spread|paravalvular|pseudoaneurysm|dehiscence :: H.vabs
micro-abscess|injection abscess :: F.ulcer
abscess|pus-filled :: A.abscess
trapped lung|fibrothorax :: A.plaque
empyema|infected fluid|^pus\b|pleural pus :: A.empy
signet ring|tram-?line :: X.signet
honeycomb|hrct :: X.honey
ground glass :: X.ggo
cystic fibrosis|sweat test :: A.cystic
cystic lung|congenital cyst|cyst, seq|sequestration :: A.cystic
bronchiectas|scarred bronchi|dilatation of medium|ciliary|tracheomalacia :: A.bronchi
bullous myring|myringitis :: ear2
ards|shock lung :: A.ards
mucus plug|mucous glands|mucus :: A.plug
segmental collapse|lobar collapse|lung collapse|massive collapse|collapse / |collapse$|^collapse|atelectasis|inflation lost :: A.collapse
delayed resolution|incomplete resolution :: X.cons
stages: congest|hepatization :: A.cons
lobar\b|consolidation|homogen :: A.cons
bronchopneumonia|patches|patchy :: A.broncho
atypical :: A.atyp
viral pneum|viral resp|influenza|coronavirus|covid|common cold|flu-like :: A.viral
aspiration \(anaer|aspiration pneum|anaerobic \(asp|necrotizing :: A.abscess
pneumonia|chest infection|respiratory infection|recurrent infection :: A.pneu
miliary :: A.miliary
ghon|primary tb|primary complex|primary \(child|first exposure :: A.ghon
latent|window period|dormant :: A.latent
cavitat|cavity|cavern :: A.cavity
extrapulmonary :: F.neckn
urinary tb :: zn
tubercul|\btb\b|acid-fast|mdr|xdr|rr-tb|hr-tb :: A.tb
sarcoid|non-caseating :: A.gran
hilar nod|hilar\b|mediastinal nodes :: A.hilar
paraquat :: poison
asbest|insulation :: asbest
silic|glass :: glassp
\bcoal|black lung :: coal
cotton|byssin :: cotton
beryll|\blamps\b :: lamp
hard metal :: fix
farmer|hay|organic antigen :: hay
birds? :: bird
pneumoconiosis|dust :: dustp
kyphosc :: kypho
plaques :: A.plaque
mesothel :: A.meso
lymphangitis :: A.lymphang
pancoast|apex\) :: A.panc
carcinoid|bronchial adenoma :: A.adeno
hoarse|laryngeal|laryngitis|voice :: F.hoarse
stridor|trachea →|laryngospasm|brassy :: F.stridor
dysphagia|esophag :: esoph
horner|sympathetic|ptosis :: F.horner
subclavian|unequal.*pulse|unequal radial :: F.pulse
facial palsy :: F.droop
svc|puffy face :: F.neckv
phrenic|hiccup|diaphragm :: X.copd
brachial|small hand muscle|wasted hand :: F.waste
trachea pulled|pulled :: A.collapse
trachea pushed|pushed :: A.effbig
metasta|disseminat|other lung|distant spread|distant org|distant met :: A.mets
peripheral mass|peripheral$|subpleural :: A.tumorp
small cell|sclc|nsclc|bronchogenic|lung cancer|carcinoma|squamous|adenocarc|large cell|central, aggr :: A.tumor
massive pe|massive pulm|saddle :: A.saddle
wedge|lung infarct|pulmonary infarct|hampton|^infarction :: A.infarct
recurrent small emb|old pulmonary emb|chronic thrombi|cteph|endarterectomy :: A.pe
pulmonary embol|=\bPE\b :: A.pe
loud p2|palpable p2|large central|graham :: A.pah
pulmonary hypert|=\bPH\b|=\bPAH\b|pulmonary artery|pulmonary pressure|mean pap|pa pressure|increased pulm :: A.pah
vasoconstriction :: A.vaso
cor pulmonale|right.sided hf|right.sided heart|right hf|right heart fail|rv failure|rv infarct|pump fails on|rv enlarg|rv dysf|right ventric|right-sided s3 :: H.rvf
pulmonary edema|lungs? flood|kerley|lung congestion|pulmonary congestion|congestion:|overloaded lung|wet rales|diffuse rales|re-expansion :: A.edema
upper-lobe veins :: X.edema
emphysema|alveolar wall|recoil|panacinar|centrilob|paraseptal :: A.emph
bulla :: A.bulla
air trapping|hyperinfl|hyper-resonan|hyperlucent|lucent|barrel|hoover|residual volume :: A.trap
flat, low|attenuated periph|narrow heart|retrosternal space|ribbon :: X.copd
copd|chronic bronchitis|chronic lung|airflow limit :: A.copd
exercise.induced :: F.run
asthma|bronchospasm|wheez|rhonchi|airway.*hyper|hyper-respons|spasm of|cough / spasm :: A.asthma
interstitial fib|pulmonary fib|lung fib|fibrosis|=\bIPF\b|=\bILD\b|dpld|interstitial lung|nsip|idiopathic pulm|scarring|restrictive spiro|restrictive pat|restrictive lung|velcro|traction :: A.fib
oily|=\bCOP\b|=\bAIP\b|dip\b|rb-ild :: A.broncho
=\bLAM\b|plch|langerhans :: A.cystic
pleural tumor|benign fibroma :: A.meso
transudate :: A.bil
exudate|exudative :: A.eff
pleural eff|effusion|pleural fluid|stony|costophrenic|pleural pus|uremic pleurisy|pleurisy|pleuritic|hydrothorax :: A.eff
oxygen \(best|long-term o|ltot|≥ 15 h :: F.nasal
high-flow :: F.masko
o₂ to|oxygen controlled|venturi|controlled o|tissue oxygen|oxygen|=\bO₂\b(?!.*[<↓]) :: o2
hypoxi|hypoxem|o₂ ↓|pao₂|spo₂|sao₂|low o₂|desaturat|o₂ < :: ionO2.lo
hypercap|co₂ ↑|high co₂|paco₂ (?:>|↑|normal|rising)|co₂ >|paco₂ >|co₂ normal|co₂ retention|co₂ narcosis|wash CO :: ionCO2.hi
co₂ ↓|low co₂|co₂ wash|hyperventil|over-ventil :: ionCO2.lo
v/q mism :: A.vq
v/q :: X.vqs
haldane|hypoxic drive :: brain.z
respiratory failure|cyanosis|cyanotic|=\bARF\b|respiratory arrest|respiratory depress :: F.bluef
reduced hb|central =|^blue|blue\b :: F.bluef
invasive|intubat|ventilator|ventilat|=\bVAP\b|vent\b :: F.vent
cpap|=\bNIV\b|bipap :: F.cpap
mandibular :: F.tooth
palate|uppp :: tonsil
inhaler|=\bMDI\b|=\bDPI\b|=\bICS\b|inhaled steroid|=\bLABA\b|=\bLAMA\b|=\bSABA\b|salbutamol|formoterol|ipratropium|tiotropium|bronchodilat|β₂-ag|β-agon|relievers|controllers|spacer|mart\b :: inhaler
nebuli :: neb
bronchoprovoc|methachol :: spiro+bolt
spirometry|=\bPFT\b|\bfev(?!er)|\bfvc|\bdlco|\btlc\b(?! ?\d)|lung function|diffusing :: spiro
pefr|peak flow :: peak
6-minute|walk :: F.run
polysomn|epworth|berlin|stop-bang :: F.snore+monitor
snor|=\bOSA\b|sleep apnea|apnea|hypovent :: F.snoref
daytime sleep|sleepiness|sleepy :: F.sleepy
insomnia :: bed
barrel chest :: A.barrel
professorial|leaning forward|sits? up|lean :: F.situp
pursed :: F.purse
accessory musc|tripod|rr\b|tachypn :: F.breath
orthopnea|lying flat|worse lying :: F.situp
\bpnd\b|1–2 h after|choking :: F.breath+moon
trepopnea|one side|on the side|lateral decub :: F.side
platypnea|upright :: F.man
bendopnea|bending :: F.breath
dyspnea|breathless|drowning|cannot complete|short of breath|exertional dys :: F.breath
frothy pink|pink froth :: sput.r
rusty :: sput.r
red.currant :: kleb
foul|fetid|halitosis|bad breath|offensive :: sput.y
purulen|sputum culture|copious|sputum :: sput
cough :: F.cough
sore throat|tonsil|pharyng|throat|streptococcal|strep infection|post-strep|psgn|asot|recent strep :: tonsil
curschmann :: spiral
creola :: creola
charcot :: crystal
eosinophil :: eosin
elastase|neutrophils, mac :: neut
macrophage :: macro
clubbing|nail.bed|nail base|bulbous :: F.club
silent chest|no breath|absent breath|↓ breath sounds|breath sounds :: steth+cross
tvf|vocal fremitus :: hand
percussion|dull :: hammer
bronchial breath|amphoric|crepit|crackle|rales|auscult|aegophony|vocal reson|steth|murmur|rumble|click|knock|gallop|s3\b|s4\b|korotkoff :: steth
mitral sten|=\bMS\b|hockey|fish-mouth|slapping|opening snap :: H.ms
mitral regurg|=\bMR\b :: H.mr
aortic sten|=\bAS\b :: H.as
aortic regurg|=\bAR\b|early diastolic|austin :: H.ar
tricuspid regurg|=\bTR\b|carvallo|giant v :: H.tr
=\bTS\b|tricuspid sten|giant a :: H.ts
pulmonary stenosis|=\bPS\b :: H.ps
=\bPR\b|pulmonary regurg :: H.pr
loud s1|s1\b :: H.s1
=\bVSD\b|septal defect|septum \( :: H.vsd
=\bASD\b :: H.asd
=\bPDA\b|ductus :: H.pda
eisenmenger|right-to-left|r→l|reversed|left-to-right|l → r|shunt :: H.eisen
fallot|squat :: H.fallot
transposition :: H.tga
truncus :: H.trunc
tricuspid atres|pulmonary atres :: H.tatr
ebstein|anomalous :: H.ebst
coarct|rib notch|radio-femoral|arm bp :: H.coarc
congenital heart|congenital disease|cyanotic congen :: H.fallot
supravalv|ring at birth|unicuspid|subaortic :: H.as
right-sided endoc|tricuspid endoc|septic lung|right → :: H.vegtr
endocarditis|=\bIE\b|vegetation|endocardial :: H.veg
prosthe|artificial|metal valve|mechanical valve :: H.prosth
tavi|tavr :: H.tavi
balloon mitral|=\bBMV\b|valvuloplast|balloon bridge|balloon \(bmv|balloon if :: H.bmv
valve repl|=\bAVR\b|=\bSAVR\b|surgical repl|replacement$|replace :: H.avr
repair :: H.repair
prolapse|=\bMVP\b :: H.mvp
bicuspid :: H.bicus
myxoma :: H.myx
la thrombus|la dilates|left atrial dil|la enlarg|big la|large la|enlarged la|la pressure|big left atrium :: H.laclot
lv thrombus|intracardiac thromb :: H.clot
torn valve|torn vessel|chordae|torn, deg|valve destruct|valve insuff|acute regurg|acute valve|cusp|leaflet|valve disease|damaged valve|degenerative calc|valvular|valve lesion :: H.torn
papillary musc|acute mr :: H.papil
free wall|rupture :: H.rupt
aneurysm of the lv|lv aneurysm|lateral aneur :: H.aneur
dissection|dissecting|tearing :: dissec
aneurysm :: aneur
aortic root|marfan|ehlers|root repair :: aneur
cardiogenic shock|low output|↓ output :: H.shock
septic shock :: sepsis
circulatory|shock|hypoperf|impending :: F.shock
hypotens|drop of bp|bp fall|sbp <|bp <|low bp|postural bp|↓ blood press|decreased blood :: cuff.down
=\bSTEMI\b|=\bMI\b|infarct|q wave|heart attack :: H.mi
total occl :: H.occl
partial|subtotal|unstable plaque|unstable angina|=\bUA\b|=\bNSTEMI\b|acs\b|acute coron :: H.subtot
prinzmetal|vasospas|coronary spasm|spasm: :: H.spasm
atheroscl|plaque|fixed ather|fixed sten :: athero
ischemi|=\bIHD\b|=\bCAD\b|=\bCCS\b|coronary|supply–demand|epicard|microvasc :: H.narrow
angina|chest pain|retrosternal|constricting|levine|site: :: F.chestp
pain at rest|rest pain :: F.restp
=\bPCI\b|stent|door-to-balloon|primary pci :: H.stent
=\bCABG\b|bypass :: H.cabg
thrombolys|streptokin|door-to-needle|fibrinolys|alteplase :: H.lysis
coronary angio|invasive angio|early angio|angiography if|catheter if :: H.angio
rate and rhythm|rhythm control :: H.af
atrial fib|=\bAF\b|fibrillatory|pulse deficit|irregularly :: H.af
flutter :: E.flut
wpw|reentr|avrt|avnrt|accessory path :: H.wpw
=\bSVT\b|atrial tachy :: H.svt
torsade|long qt|qt\b|brugada|channelopathy :: E.longqt
=\bVT\b|ventricular tach|ventricular arr|≥ 3 consec :: H.vt
=\bVF\b|ventricular fib :: H.vf
arrest|asystole|sudden death|sudden cardiac|sudden brief|cpr :: H.arrest
mobitz ii|mobitz 2 :: E.mob2
mobitz i\b|mobitz i:|pr grows|pr length :: E.mob1
1st degree|1st:|long pr|pr >|pr prolong|pr 120 :: E.pr1
complete.*block|3rd degree|3rd:|dissociated|cannon :: E.chb
heart block|av block|conduction|conduction def|block\b :: H.avb
sick sin|sinus node|sa node|sinus arrest|slow af :: H.sick
stokes|adams :: F.faint
bradycard|< 60 bpm|slow pulse|slow$ :: H.slow
sinus tachy|tachycard|fast pulse|palpit|heartbeat|pulse > :: H.fast
ectopic|pvc|dropped beat|extrasyst :: E.pvc
arrhythm|electrical :: H.svt
permanent pace|pacemaker|pacing|pacer :: H.pacer
=\bICD\b|defibrillator :: H.icd
=\bCRT\b|lbbb :: H.crt
dc cardio|dc shock|synchron|cardioversion|defibril|=\bDC\b|unstable = dc :: H.dc
ablation|=\bEPS\b|ep study :: H.ablat
vagal|carotid massage|carotid sinus|valsalva :: F.carot
implant|leads → :: H.pacer
pericardiocent :: H.tapp
pericardiect :: H.window
tamponade|electrical alt|beck’s|beck =|muffled|distant heart|distant \( :: H.tamp
constrict|calcified pericard|rigid, thick|septal bounce|kussmaul|rapid y :: H.constr
pericardial|flask|swinging :: H.effu
pericarditis|rub\b|dressler|pericardium :: H.peric
myocardit|myopericard :: H.myoc
hocm|=\bHCM\b|hypertrophic c|myectomy|outflow obs|lvoto|sarcomere :: H.hcm
=\bDCM\b|dilated cardio|dilated, hfref|cytoskel|peripartum|lv dilat|dilated :: H.dcm
=\bRCM\b|restrictive cardio|restrictive c|small, stiff|big atria|stiff ventr|stiff, big :: H.rcm
=\bARVC\b|fatty rv|fibrofatty|desmosome :: H.arvc
takotsubo|non-compact|cardiomyop :: H.dcm
rv hypert|rv heave|parasternal|=\bRVH\b :: H.rvh
=\bLVH\b|thick lv|lv hypert|ventricular hyper|strained heart|thick; |^thick :: H.lvh
cardiomegaly|big heart|enlarged heart :: X.big
hfpef|diastolic fail|restricted fill|diastolic fill|preserved :: H.stiff
heart failure|=\bHF\b|=\bCHF\b|=\bLVF\b|=\bHFrEF\b|=\bHFmrEF\b|=\bAHF\b|lv failure|failure of the vent|lv dysf|ef <|ef ↓|low ef|lvef|ventricular fail|heart:$|weak heart|muscle dies|decompens|right-sided /|backward|congestive :: H.fail
ejection frac|stroke vol|big stroke :: H.out
hyperdynamic|displaced apex|apex :: H.big
high output|thyrotox|hyperthyr|thyroid \(↑ :: thyr.hi
hypothyr|myxed|low thyroid :: thyr.lo
thyroid|=\bTSH\b|goit :: thyr
parathyr|=\bPTH\b|osteitis :: bone.o
pheochrom|vma|catechol|metaneph|suprarenal mass :: adre.t
conn\b|conn,|aldosteron|=\bRAAS\b :: adre
addison|adrenal insuff|hypoadrenal|cortisol ↓|↓ cortisol :: adre+down
cushing|round face|truncal|moon :: F.moonf
acromeg|overgrowth :: F.hand+up
gynecomast|male breast :: F.gyn
growth|gland :: thyr
water intox|overload of water|siadh|inappropriate adh :: brain.w
hypercalc|ca²⁺ ↑|calcium ↑|calcium > :: ionCa.hi
hypocalc|calcium ↓|calcium < :: ionCa.lo
trousseau|carpopedal :: F.trous
chvostek|tetany|tingling :: F.tetany
encephalop|confus|delirium|psych|dementia :: F.conf
subarach|intracranial hem|cerebral hem|brain: stroke, h|bleeding brain|hemorrhage, inf|subcortical bleed|intracranial ble|intracranial h :: brain.r
stroke|=\bTIA\b|cerebral inf|cerebrovas|ischemic stroke|old stroke :: brain.i
brain metast|brain ct|brain: morning :: X.brainm
brain swell|disequil|cerebral edema|enters the brain|brain → edema|herniat|intracranial (?:p|t|e)|=\bICP\b :: brain.w
brain shrink|demyelin|pulls water out :: brain.s
meningit|mening :: brain.p
seizure|convuls|\bfits?\b|epilep|eclampsia :: F.fit
coma|unconsc|lethargy|gcs :: F.coma
drows|sedat|lethar :: F.drow
syncope|faint|collaps|loss of consc :: F.faint
dizz|light-?head :: F.dizzy
headache|hypertensive enc|=\bcns\b :: F.headf
retinop|retina|fundus|roth|retinal :: eye.h
papilled|cotton-wool|malignant ht :: eye.p
optic neur|red–green|red from green|vision|visual|yellow vis :: eye.c
photoph|eye: |uveitis|\beye\b :: eye.r
cornea :: eye
hearing|deaf|ototox|sound →|fetal deaf :: deaf
neuropath|neuritis|restless|paresth|brachial pl|gangl :: nerve.x
rhabdo|myoglob|crush|myopath|muscle: weak|muscle weak|weakness|muscle →|paralys|cramps|muscle wast :: muscle.x
guillain|neuromusc|weak diaph|chest wall$ :: muscle.x
gout|\buric\b|hyperuric|\burate :: F.gout
polyarth|migratory|joints: :: F.migr
arthritis|arthralg|\bjoints?\b|shoulder|rheumatoid|sjögren|scleroderma|ankylos|=\bRA\b|rheumatic dis|connective|collagen :: F.knee
osteodys|bone dis|bone: |osteopor|osteomal|adynamic|bone min|bone not|turnover|mineral :: bone.o
fracture :: bone.x
osteitis|\bbone\b|bone scan|bone pain :: X.bones
spine|pott|cervical sp|disc\b :: spineb
frozen should :: F.knee+ice
lupus nep|lupus|=\bSLE\b|malar|erythematosus|dsdna :: F.malar
rheumatic fever|rheumatic heart|rheumatic, |^rheumatic|rheumatic$|rheumatic reac|rheumatic :: tonsil
syphilis :: spiral
sydenham|chorea :: F.tremor
marginatum :: F.marg
nodules, sub|subcutaneous|cutaneous|^nodules :: F.nodul
osler :: F.osler
janeway :: F.janew
splinter :: F.splint
petech|low platelet|platelets <|thrombocyt|hit\b :: F.pet
purpura|bruis|bleeding tend|bleeding,|diathesis|=\bDIC\b|abnormal clot|=\bTTP|hus\b :: F.purp
quincke|capillary pul|capillary ref :: F.quinc
de musset|nodding|head nod :: F.nod
corrigan|carotid|collapsing|wide pulse|hill|bounding|pulse pressure :: F.carot
mueller|müller|uvula :: tonsil
becker :: eye
parvus|slow-rising|small pulse|weak pulse|thready|pulseless|pulse\b :: F.pulse
asterixis|flapping :: F.flap
pallor|pale\b :: F.palef
jaundice|bilirubin|icter :: F.yelf
rash|erythema|dermatos|urticar|skin: ery :: F.rash
prurit|itch|scratch :: F.itch
pigment|acanthosis :: F.pigm
striae :: F.striae
spider :: F.spider
frost :: ice
calciphyl|gangrene|ulcer, gang :: F.gang
\bulcer|ulceration :: F.ulcer
cold limb|cold leg|cold clammy|cold sweat|cold extrem|perishing|cold hand|hypoperfused|cold:|^cold|clammy :: F.handc
claudic :: F.claud
warm\b|hands? warm :: F.handw
swollen calf|=\bDVT\b|deep vein|legs\b.*clot|calf|varicose :: F.dvt
systemic emb|emboli:|embolism|embolus|emboli\b|limb isch|mesenter :: embol
hypercoag|antithrombin|thrombophil|antiphosph|fibrinogen|thick blood|sticky|hypervisc|thrombos|thrombus|thrombi|clot :: clot
vasculit|anca\b|small-vessel|endarterit|takayasu :: vasc
neck veins|\bjvp\b|jugular|hepatojug|distended vein|=\bCVP\b|venous pressure :: F.neckv
goodpast|anti-gbm :: R.anti
nephrotic|heavy prot|podocyt|glomerular prot :: R.leak
nephritic|glomerulonep|=\bGN\b|glomerular hem|renal hemat|glomerular$|glomerular dis :: R.bleed
rpgn|crescent :: R.cres
\biga\b :: R.mes
mpgn|cryoglob|immune complex|subendoth :: R.subend
membranous|subepith|humps|pla2r :: R.subepi
minimal change|=\bMCD\b|foot process :: R.podo
fsgs|sclerosing|scar in some|scarred glom :: R.scl
diabetic neph|diabetic kid|diabetic$ :: R.scl+sugar
amyloid|starch-like :: amyl
myeloma|light chain|paraprotein :: tube#MYELOMA
mesangi :: R.mes
creatinine cl|gfr|filtration :: R.glom
=\bATN\b|tubular nec|muddy|granular cast :: R.atn
=\bAIN\b|interstitial neph|interstitium|wbc cast|eosinophiluria :: R.ain
=\bCIN\b|chronic interst|tubulointer|balkan|analgesic neph :: R.cin
rbc cast :: R.castr
fatty cast :: R.castf
hyaline :: R.casth
\bcasts?\b :: R.castm
dysmorph :: R.dys
isomorph :: R.iso
papillary nec :: R.papnec
cortical nec :: R.cortnec
pyeloneph|pyelitis|renal pelvis|loin pain|flank :: R.pyel
polycystic|=\bPKD\b :: R.poly
hydronep|back press|calyces :: R.hydro
prostat|bph\b :: R.prost
nephrocalc|kidney stone|\bstones?\b|calcul|staghorn :: R.stone
obstruct|stricture|blocked cath|neurogenic blad|bladder|postrenal|ureter :: R.obst
reflux, |vesico|reflux$ :: R.reflux
renal artery|renovasc|abdominal bruit|unequal kid|unequal size|=\bRAS\b :: R.ras
renal vein :: R.rvt
horseshoe :: R.horse
single kidney|kidney absent :: R.single
small kid|small, |small \(|shrunken|echogenic|small smooth|=\bCKD\b|=\bESRD\b|chronic kidney|chronic renal|renal failure|kidney fail|end-stage :: R.small
low flow|renal perf|low distal :: R.low
=\bAKI\b|acute kidney|kidney injury|acute renal|cardiorenal|kidney → :: R.aki
contrast :: R.contrast
nephrotox|toxic|aminoglyc|cisplat|gentamic|vancomycin.*atn :: R.tox
renal biopsy|biopsy after|kidney biopsy|bleeding: hematuria :: R.biopsy
hemodialys|dialyzer|=\bHD\b|dialysis machine :: R.hd
peritoneal dial|=\bPD\b|capd|=\bAPD\b|ccpd|tidal|exit-site|tenckhoff|peritone :: R.pd
diffusion|small molecule|semiperm :: R.memb
ultrafilt :: R.ultra
convection :: R.conv
dialys|crrt|=\bRRT\b|renal replacement :: R.hd
vascular access|central catheter|catheter infe|subclavian, fem|no access|lines\b :: R.cath
transplant|rejection|donor :: R.tx
urem|retained tox|excretes waste|metallic|uremic :: R.waste
erythropoietin|=\bESA\b|=\bEPO\b :: R.epo
renin :: R.renin
vitamin d|calcitriol|vit\. d :: R.vitd
hematuria|red urine|red or froth|gross|blood in urine|cola|smoky|red, pink|dark hem|red body :: urine.c
clots present|clots :: urine.r
foam|froth|proteinur|albuminur|urine protein|=\bACR\b|protein ≥|g/day|protein > :: urine.f
oligur|urine <|anuria|urine 0 :: urine.low
polyur|nocturia|diuretic phase|diabetes insip|cannot concentr|urine output ↑ :: urine.hi
dysuria|turbid|pus cells|pyuria|urine culture|urinary|=\bUTI\b :: urine
fena|urine na|urine analysis|urinalysis|dipstick|urine sed|urine micro|urine:|urine\b :: dip
hyperkal|k⁺ ↑|k⁺ >|k⁺ high|high k|serum k|k⁺ refr|peaked|tall t :: ionK.hi
hypokal|k⁺ ↓|k⁺ <|low k|flat t|u wave :: ionK.lo
hyponat|na⁺ ↓|na⁺ <|low na|dilutional|low sodium :: ionNa.lo
hypernat|na⁺ ↑|na⁺ > :: ionNa.hi
hypomag|mg²⁺ ↓ :: ionMg.lo
=\bMg|magnes :: ionMg
phosph :: ionP.hi
alkalos|ph > :: ionHCO3.hi
acidos|\bph (?:fall|<|↓)|=\bH⁺|ketoacid|lactic|=\bDKA\b|anion gap|ammonium :: ionH.hi
hco₃⁻? ?↓|low bicarb|bicarbonate ?↓|bicarb ↓ :: ionHCO3.lo
hco₃⁻? ?↑|bicarbonate ?↑ :: ionHCO3.hi
bicarb|hco₃ :: ionHCO3
k⁺|potass :: ionK
na⁺|sodium :: ionNa
ca²⁺|calcium glu|calcium :: ionCa
salt rest|salt < |low salt|salt and|restrict salt|salt restriction|no salt :: noSalt
excess salt|salt gain|\bsalt\b :: salt
water rest|restrict water|fluid restr|restrict / :: noWater
dehydrat|hypovol|volume depl|depleted|water loss|dry mouth|turgor|thirst|no drinking|vomiting, diar :: F.thirst
overload|fluid retent|volume exp|expanded|anasarca|hypervol :: F.swol
puffy eyes|periorbital|face edema|nephrotic edema :: F.puffy
ascit|spontaneous bact :: F.ascit
scrotal :: F.scrot
lymphed|filaria|lipedema|node dissect|lymph block :: F.swol
pitting|leg swell|leg edema|ankle|dependent|edema|swelling :: F.pit
hepatomeg|tender liver|congested liver|big liver|right hypoch|ruq|liver congest :: liver.big
cirrhos|liver dis|portal|hepatic ed|chronic liver :: liver.c
hepatitis|liver: |liver enz|hepatotox|ast /|alt\b|hbv|hcv|liver func|liver test|liver x :: liver.x
liver|hepat :: liver
varic|melena|hematem :: varix
spleen|splenom :: spleen
pancrea|amylase :: panc
gerd|reflux|regurgitat|heartburn :: reflux
peptic|gastric ulc|gastrit|epigast|dyspep :: stom.u
diarrh|laxat|colitis|ibd\b|gut:|git\b|constip|ileus|bowel|enteropathy|malabsor|intestin|colonoscop|colon|diverticul|colostomy|gastrectomy :: bowel
nausea|vomit|anorex|emesis|loss of app :: F.vomit
gallbl|chole(?!st)|biliary :: gb
hernia :: F.belly
abdominal|belly :: F.belly
polycyth|erythrocytos|hematocrit|hb ↑|too much hb :: ionHb.hi
anemi|hb ↓|hb <|hemoglobin|normocytic|iron def|ferritin|hb \+|folate|b12 :: rbc.p
hemolys|hemolyt|hemolyzed :: rbc.broken
transfus :: bag
iron\b|hepcidin :: ionFe
leukocyt|wbc|=\bTLC\b|leukopen :: wbc
lymphocyt|lymphoma|leuk :: lymph
lymph node|lymphaden|\bnodes?\b|supraclav|cervical, ax|axillary :: F.neckn
hypoglyc|glucose ↓ :: sugar+down
hypergly|insulin res|insulin lack|diabet|=\bDM\b|=\bT2DM\b|hba1c|glucose|sugar :: sugar
insulin :: insulin
hyperlip|lipids? ↑|dyslip|lipid|cholest|ldl|lipiduria|triglyc|tg >|xanth :: lipid.hi
hypoalb|albumin (?:↓|low|lost)|low albumin|oncotic|protein-los|negative nit|serum alb|albumin\b|protein loss :: protein.lo
protein 0|protein\b :: protein
hypertension in preg|preeclam|gestational|superimp :: F.preg+cuff
hypertens|=\bHTN\b|high bp|high pressure|bp >|bp ↑|sbp|dbp|blood pressure|over-pressure|target bp|bp\b|afterload :: cuff
obes|bmi|overweight|central ob|fat\b.*diet|greasy :: F.obese
weight loss|cachex|thin\b|wast|malnour|malnut|underweight|nutrition poor|poor intake|poor weight :: F.thin
weight|waist :: scale
smok|cigar|tobacco|pack\b|vaping|cannabis :: cig
alcohol|wine|cirrhotic alc :: wine
air pollut|biomass|fuel :: factory
pollut|irritant|strong smell :: factory
occupation|worker|job|isocyan|grains|exposure to|shipyard|wood\b :: F.worker
allerg|atop|pollen|mites?\b|house dust|dander|rhinit|extrinsic|seasonal :: flower
ige\b|skin.prick|prick :: F.prick
nasal|nose|sinusitis|polyps|rhinosin :: nosep
stress|emotion|anx|panic|depress|mood|suicid|mind|angor|sense of imp|sense of dr :: F.anx
cold air|cold\b|weather|winter :: ice
exertion|exercise|exert|physical|unfit|sport|effort|rehab|activity :: F.run
eating|meal|heavy meal|4 e’s :: plate
crowd|contacts|overcrow|household|community|neighbors :: F.crowd
healthcare|health work|nurse :: F.nurse
elder|old age|\bage\b|> 65|≥ 65|> 60|old\b|aged|years? old :: F.manold
child|infant|congen|premat|kid’s|birth|young|early child|adolescent|neonat|low birth :: F.child
=\bFemale|\bwomen\b|\bwoman\b|menses|menopaus :: F.woman
\bmale\b|\bmen\b|\bman\b :: F.man
libido|erectile|testost|infertil|ovulat|sexual|marital :: sexm
pregnan|cesarean|delivery|deliver|postpart|expecting|obstet|breast-feed|abort|fetal|teratog|lactat :: F.preg
pills\b|estrogen|contracept|oral contr :: pill.pack
family|hered|genetic|famil|mendel|gene|inherit|polygenic|antitryps|alport :: dna
bed rest|immobil|lying still|long travel|bedridden|hospitaliz|travel|standing :: F.bed
\bicu\b|intensive|\bccu\b|monitor,|\bmods\b|organ fail|every organ :: F.icu
hospital|ward|admission|admit|inpatient :: hospital
outpatient|home\b|clinic :: house
hydralaz|minox|nitropruss|vasodilat|bosentan|sildenaf|riociguat|prostacyc|afterload red|dilate :: dilat
nitrate|nitroglyc :: rx#NITRATE
clopidog|antiplatel|dual anti :: rx#CLOPI
aspirin|salicyl|antipyret :: aspirin
nsaid|ibuprof|indometh|analges :: rx#NSAID
colchic :: rx#COLCH
anti-il|anakin :: biol
biologic|anti-ige|anti-il-5|monoclonal|omaliz :: biol
heparin|lmwh|enoxap|aptt :: syringe#HEPARIN
warfarin|\binr\b :: rx#WARFARIN
noac|doac|rivarox|apixab :: rx#NOAC
anticoag|thinner :: thin
ivc filter :: net
statin :: rx#STATIN
β-block|carvedil|bisopr|labetal|metopr|beta-bl|bb\b :: rx#BB
acei|ace inhib|ace-inh|ramipr|enalap|efferent :: rx#ACEI
arni|sacub :: rx#ARNI
=\bARB :: rx#ARB
=\bMRA\b|spironol|amilor|k-sparing|eplere :: rx#MRA
sglt2|dapagl :: rx#SGLT2
ccb|verap|diltia|nifed|amlod|dihydrop|nicard :: rx#CCB
digoxin|digital|digibind|fab\b :: rx#DIGOXIN
amiodar|antiarrhyth|quinid|flecain :: rx#AMIOD
ivabrad :: rx#IVABRAD
adenos :: syringe#ADENOS
atropin :: syringe#ATROPIN
adrenal|noradren|vasopress|dobutam|inotrop|dopamin|iabp|vad\b|assist :: syringe#INOTROP
methyldopa :: rx#METHYLD
thiazid|chlorthal|indapam :: rx#THIAZID
furosem|loop diur|diuretic|tolvapt|diures :: tap
morphin|opio|narcot|opiat :: syringe#MORPHIN
α-block|phentol|prazos :: rx#ALPHA
steroid|predniso|hydrocort|cortico|dexameth|glucocort :: ster
cyclophosph|cyclospor|tacrol|mycophen|azathiop|immunosup|calcineur|cytotox|=\bCNI\b|hydroxychl :: rx#IMMUNO
immunocomp|immunodef|aids|hiv\b|hypogammag :: virus+anti
plasma exch|plasmaph :: plex
isoniaz|^h:|=^H\b :: pill#INH
rifamp|=^R\b :: pill#RIF
pyrazin|=^Z\b :: pill#PZA
ethambut|=^E\b :: pill#EMB
streptomyc|=^S\b :: syringe#STREP
hrze|2 hrz|hre\b|=\bHR\b|3hp|3hr|6h\b|bpalm|bedaquil|linezol|clofaz|cycloser|delaman|pretom|ethionam|=\bPAS\b|regimen|anti-tb|dots :: pills
pyridox|b6 :: pill#B6
vaccin|bcg|immuniz|prophyl :: vax
vancomyc|mrsa|flucloxac :: abx
macrolid|azithrom|clarithrom|doxycyc|quinolon|levoflox|moxiflox|ceftriax|cephalosp|β-lactam|penicill|piperac|tazobact|meropen|cefepime|amoxic|co-amox|metronid|clindam|sulfa|trimethop|benzath|antibiot|antimicrob|roflumil :: abx
mgso|magnesium sulf :: syringe#MGSO4
theophyl|montelu :: rx#THEOPH
insulin iv :: insulin
kayexal|patirom|resin|szc|binder|bisphosph :: rx#BINDER
potassium chl|kcl :: drip#KCL
hypertonic|3% :: drip#3%
dextrose|5% dex :: drip#D5
saline|crystall|iv fluid|fluids?\b|volume|rehydr|restore|fluid chall :: drip
antidep :: pill
chemo|bleomyc|methotrex|doxorub|vincris|antineop :: chem
radiat|radioth|irradiat|radon|uranium :: radio
transf :: bag
embolectomy|surgery|surgical|operat|operable|anesth|neurosurg|debulk|excis|cardiac interv|cardiac surg|appendic :: scalpel
decompress|shunting :: A.needle
trauma|injury|accident|head inj|wound|burns?\b :: crash
hemorrhage|bleed|blood loss|epistax|haemorr :: drops
sepsis|septic|bacterem|hematogen|septicem :: sepsis
staph|cocci :: staph
diplococ|pneumococc|strep\. pneumo :: diplo
klebs :: kleb
pseudom :: pseudo
moraxel|h\. infl|haemoph :: haemo
mycoplas :: myco
chlamyd :: chlam
legion :: legio
coxiel|q fever :: coxi
viridans|strep|enterococ|bovis|hacek :: strep
e\. coli|gram.?neg|g− :: gneg
anaerob :: anaer
fung|candid|histopl|pneumocys|oral cand|thrush :: fungi
schistos|bilharz|granuloma :: worm
lyme|diphth|pertuss|measl|typical|organism|bacteri|germ|microb|infect|virulence|colonizat :: germ
virus|viral|urti|rsv|covid :: virus
immune|autoimm|antibod|ana\b|rf\b|hypersens|type iii|serolog|immunolog :: anti
complement|\bc3\b|c4\b|hypocompl :: compl.lo
malignan|cancer|tumou?r|neoplas|mass\b|metast|breast ca :: tumor
fever|temp|°c|pyrex|rigor|t < 36 :: F.hotf
night sweat|sweat|diaphor :: F.sweats
fatigue|tired|malaise|exhaust|weak$ :: F.tired
drug history|other drugs|drugs?\b|dose|adherence|medication|pharmac :: rx
stop\b|avoid|withdraw|discontinue :: no
blood culture|cultures?\b.*blood|≥ 3 sets :: bcx
genexpert|xpert|=\bPCR\b|mtb dna|naat :: genex
\bzn\b|smear|gram stain :: zn
löwenst|bactec|culture|sensitiv|suscept :: lj
tuberculin|\bppd\b|induration|=\bTST\b :: F.tst
igra :: tube#IGRA
ada\b :: fluidt
cytolog|malignant cells :: microscope
light’s|ldh :: fluidt
troponin|ck-mb|cardiac enz|enzymes :: tube#TROP
bnp :: tube#BNP
d-dimer :: tube#DDIMER
abg\b|blood gas|arterial blood :: F.abg
\bcbc\b|blood picture|complete blood :: tube#CBC
\bcrp\b|procalc|\besr\b :: tube#CRP
creatinine|u&e|kidney funct|renal funct|urea|bun\b|cystatin|electrol :: tube#CREAT
\bck\b :: tube#CK
hla\b|blood test|labs?:|labs?\b|serum|screen :: tube
electrophor :: tube
doppler|leg us :: X.dop
echo\b|=\bTTE\b|=\bTEE\b|echocard|wall motion|valve area|gradient :: X.echo
=\bST\b|st elev|st ↑ :: E.ste
st depres|st ↓ :: E.std
t inver|t inv :: E.tinv
s1q3 :: E.s1q3
p pulm :: E.ppul
sine wave :: E.sine
no p\b|absent p|p lost|p wave|p before :: E.nop
low voltage :: E.lowv
wide qrs|qrs :: E.wide
holter|loop recorder|ambulatory ecg :: E.large
stress ecg|treadmill|exercise test|exercise ecg :: E.std+run
=\bECG\b|leads?\b|electrocard|rhythm|sinus rhythm|rate = :: E.norm
ctpa|ct pulm|filling defect :: X.ctpa
ct angio|mr angio|aortograph :: X.dissect
ct chest|chest ct|=\bCT\b.*(?:chest|lung)|staging|=\bTNM\b :: X.ctmass
pet\b|spect|nuclear|isotope :: X.pet
mri|cmr|=\bMR\b :: X.mri
=\bCT\b|tomograph :: X.ct
bone scan :: X.bones
ultrasound|=\bUS\b|sonogr :: X.usk
cxr|x-ray|radiogr|opacity|film|shadow|air bronch :: X.norm
catheterization|right heart cath|catheter|swan :: H.twire
tilt :: tilt
biopsy|histolog|needle asp :: needleb
bal\b|lavage :: A.scope
microscop :: microscope
autopsy|post-mortem|\bdeath|died|mortal|fatal :: rip
psycho|social|consequences :: F.sad
education|counsel|reassur|advice|explain|technique|teach :: note
follow|monitor|review|check\b|watch|observe|repeat :: calendar
team|refer|specialist|consult :: doctors
rest\b|bed rest :: F.bed
support|supportive|general meas|nutrition|diet|dash|eat well :: plate
protect|prevent|safe\b|reduce risk|secondary prev|primary prev :: shield
risk|danger|warning|emergency|urgent|threat :: warn
hours?|minutes?|\bmin\b|seconds?|\bsec\b|hrs?\b|acute|abrupt|sudden|quick|rapid|fast :: clock
days?|weeks?|months?|years?|chronic|gradual|slow|long :: calendar
high|increase|raised|elevated|rise|↑|more|excess :: up
low|decrease|reduced|fall|↓|less|loss :: down
none|absent|\bno\b|not\b|never|negative|without :: cross
yes|present|positive|always|normal|good|excellent :: check
idiopathic|unknown|unexplained|unclear|cause :: q
'''.strip().split('\n')]
import re
def split(p):
    o=[''];d=0
    for ch in p:
        if ch in '([': d+=1
        if ch in ')]': d-=1
        if ch=='|' and d==0: o.append('');continue
        o[-1]+=ch
    return o
NB=r'(?<![A-Za-z])'
MID=('gfr','arrhythm','embolism','emboli','thyroid','bnp','viral','edema','ventilat','pneumothorax','eclampsia','arteriovenous','infect','lobar','hemoglobin')
def wb(x):
    e=x.startswith('=');y=x[1:] if e else x
    if y[0] in '^(\\≥≤<>↓↑%3' or y.lower().startswith(MID) or not y[0].isalpha(): return x
    return ('=' if e else '')+NB+y
def comp(p):
    a=[wb(x) for x in split(p)];cs=[x[1:] for x in a if x.startswith('=')];ci=[x for x in a if not x.startswith('=')]
    return [re.compile('|'.join(cs))] if cs and not ci else [re.compile('|'.join(ci),re.I)] if not cs else [re.compile('|'.join(ci),re.I),re.compile('|'.join(cs))]
R=[(comp(p),t.strip()) for p,t in D]
def plain(s): return re.sub(r'\s+',' ',re.sub(r'\*\*|~~|==','',re.sub(r'\[\[\w+\|(.+?)\]\]',r'\1',s))).strip()
def look(t,why=False):
    t=plain(t)
    for i,(rx,tok) in enumerate(R):
        for r in rx:
            m=r.search(t)
            if m: return (tok,m.group(0)) if why else tok
    return (None,None) if why else None
