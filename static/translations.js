// ═══════════════════════════════════════════════════════════════
//  Tunis EMS — Translation System
//  Supports: English (en), French (fr), Arabic (ar)
//  Usage: add data-i18n="key" to any HTML element
//  Arabic automatically switches page to RTL
// ═══════════════════════════════════════════════════════════════

const TRANSLATIONS = {

  en: {
    // ── NAV ──────────────────────────────────────────────────
    "nav.brand":          "Tunis EMS",
    "nav.live":           "LIVE",
    "nav.logout":         "Logout",
    "nav.command":        "COMMAND",
    "nav.hospital":       "HOSPITAL",
    "nav.tracking":       "Live Tracking",
    "nav.road_incidents": "🚧 Road Incidents",
    "nav.manage_staff":   "👥 Manage Staff",
    "nav.dashboard":      "← Dashboard",

    // ── LOGIN ─────────────────────────────────────────────────
    "login.welcome":      "Welcome back",
    "login.select_role":  "Select your role to continue",
    "login.officer":      "Officer",
    "login.hospital":     "Hospital",
    "login.family":       "Family",
    "login.username":     "Username",
    "login.password":     "Password",
    "login.signin":       "Sign In →",
    "login.track":        "Track My Family Member →",
    "login.new_here":     "New here?",
    "login.create_acc":   "Create a tracking account",
    "login.have_acc":     "Already have an account?",
    "login.signin_link":  "Sign in",
    "login.full_name":    "Your Full Name",
    "login.choose_user":  "Choose a Username",
    "login.create_btn":   "Create Account & Track →",
    "login.case_id":      "Emergency Case ID",
    "login.hero_title":   "Emergency Response Reimagined.",
    "login.hero_sub":     "Real-time dispatch, live ambulance tracking, and hospital coordination — all in one platform.",
    "login.feat1":        "AI-powered ambulance dispatch",
    "login.feat2":        "Live GPS tracking for families",
    "login.feat3":        "Hospital bed & resource management",
    "login.feat4":        "Shortest-path routing on Tunis roads",

    // ── DISPATCHER ────────────────────────────────────────────
    "disp.title":         "Situation Overview",
    "disp.network":       "Road Network",
    "disp.log":           "Dispatch Log",
    "disp.hospitals":     "Hospitals",
    "disp.emergencies":   "Emergencies",
    "disp.unassigned":    "Unassigned",
    "disp.dispatched":    "Dispatched",
    "disp.avg_eta":       "Avg ETA",
    "disp.active":        "Active",
    "disp.waiting":       "Waiting",
    "disp.en_route":      "En Route",
    "disp.minutes":       "Minutes",
    "disp.nodes":         "nodes",
    "disp.edges":         "edges",
    "disp.map_label":     "Live Map — Tunis Metropolitan Area",
    "disp.units":         "units",
    "disp.active_routes": "active routes",
    "disp.operator":      "OPERATOR",

    // ── HOSPITAL ─────────────────────────────────────────────
    "hosp.title":         "Hospital Resources",
    "hosp.sub":           "Real-time capacity, incoming patients & equipment status",
    "hosp.incoming":      "Incoming Patients",
    "hosp.capacity":      "Hospital Capacity",
    "hosp.fleet":         "Ambulance Fleet",
    "hosp.en_route":      "En Route",
    "hosp.pending":       "Pending",
    "hosp.in_fleet":      "In Fleet",
    "hosp.avg_eta":       "Avg ETA",
    "hosp.alert":         "ambulance(s) en route — prepare receiving teams",
    "hosp.avg_eta_label": "Average ETA",
    "hosp.no_patients":   "No patients currently en route.",
    "hosp.available":     "● Available",
    "hosp.beds_free":     "beds free",
    "hosp.urban":         "Urban",
    "hosp.missing_title": "Report Today's Missing Resources",
    "hosp.missing_sub":   "Check every item your hospital does NOT have available today.",
    "hosp.no_missing":    "✓ No missing resources reported today.",
    "hosp.save_report":   "Save Today's Report",
    "hosp.currently_missing": "Currently missing",

    // ── FAMILY TRACKING ───────────────────────────────────────
    "fam.dispatched":     "Ambulance Dispatched",
    "fam.on_the_way":     "Help is on the way for your family member",
    "fam.eta_label":      "Estimated Arrival",
    "fam.minutes_away":   "minutes away",
    "fam.amb_details":    "🚑 Ambulance Details",
    "fam.unit":           "Unit",
    "fam.emg_type":       "Emergency Type",
    "fam.severity":       "Severity",
    "fam.eta":            "ETA",
    "fam.destination":    "Destination Hospital",
    "fam.case_id":        "Case ID",
    "fam.timeline":       "📍 Status Timeline",
    "fam.received":       "Emergency Received",
    "fam.assigned":       "Ambulance Assigned",
    "fam.en_route":       "En Route",
    "fam.on_scene":       "On Scene",
    "fam.transporting":   "Transporting to Hospital",
    "fam.dispatched_txt": "dispatched",
    "fam.heading":        "is heading to the location",
    "fam.no_amb":         "No Ambulance Assigned Yet",
    "fam.no_amb_sub":     "All units are currently responding to other emergencies. Please call 197.",
    "fam.locating":       "Locating nearest unit...",
    "fam.stay":           "Please stay on this page",
    "fam.arrived":        "Arrived!",

    // ── INCIDENTS ────────────────────────────────────────────
    "inc.title":          "🚧 Road Incident Hub",
    "inc.report":         "🚧 Report a Road Problem",
    "inc.hint":           "Click the map to pin the location, then fill in the details",
    "inc.type":           "Incident Type",
    "inc.road_closed":    "Road Closed",
    "inc.construction":   "Construction",
    "inc.flooded":        "Flooded",
    "inc.damaged":        "Damaged",
    "inc.fully_blocked":  "Fully blocked",
    "inc.works":          "Works in progress",
    "inc.water":          "Water on road",
    "inc.broken":         "Broken surface",
    "inc.location":       "Location (click map to set)",
    "inc.click_hint":     "👆 Click anywhere on the map to pin the problem location",
    "inc.description":    "Description",
    "inc.submit":         "🚧 Report Incident",
    "inc.active":         "Active Incidents",
    "inc.resolved_today": "Resolved Today",
    "inc.no_active":      "No active incidents",
    "inc.resolve":        "✓ Resolve",
    "inc.pin_hint":       "📍 Click to drop an incident pin",
    "inc.reporting":      "Reporting…",

    // ── ADMIN STAFF ──────────────────────────────────────────
    "admin.title":        "👥 Staff Management",
    "admin.sub":          "Add or remove dispatcher accounts. Only admin can access this panel.",
    "admin.add":          "➕ Add New Dispatcher",
    "admin.full_name":    "Full Name",
    "admin.username":     "Username",
    "admin.password":     "Password",
    "admin.create_btn":   "➕ Create Dispatcher Account",
    "admin.current":      "🚨 Current Dispatchers",
    "admin.creating":     "Creating…",
    "admin.remove":       "🗑 Remove",
    "admin.dispatchers":  "dispatcher(s) registered",
  },

  fr: {
    // ── NAV ──────────────────────────────────────────────────
    "nav.brand":          "Tunis SAMU",
    "nav.live":           "EN DIRECT",
    "nav.logout":         "Déconnexion",
    "nav.command":        "COMMANDEMENT",
    "nav.hospital":       "HÔPITAL",
    "nav.tracking":       "Suivi en direct",
    "nav.road_incidents": "🚧 Incidents Routiers",
    "nav.manage_staff":   "👥 Gérer le Personnel",
    "nav.dashboard":      "← Tableau de bord",

    // ── LOGIN ─────────────────────────────────────────────────
    "login.welcome":      "Bon retour",
    "login.select_role":  "Sélectionnez votre rôle pour continuer",
    "login.officer":      "Agent",
    "login.hospital":     "Hôpital",
    "login.family":       "Famille",
    "login.username":     "Nom d'utilisateur",
    "login.password":     "Mot de passe",
    "login.signin":       "Se connecter →",
    "login.track":        "Suivre mon proche →",
    "login.new_here":     "Nouveau ici ?",
    "login.create_acc":   "Créer un compte de suivi",
    "login.have_acc":     "Vous avez déjà un compte ?",
    "login.signin_link":  "Se connecter",
    "login.full_name":    "Votre nom complet",
    "login.choose_user":  "Choisir un nom d'utilisateur",
    "login.create_btn":   "Créer un compte et suivre →",
    "login.case_id":      "Numéro du dossier d'urgence",
    "login.hero_title":   "L'Urgence Médicale Réinventée.",
    "login.hero_sub":     "Dispatch en temps réel, suivi d'ambulance en direct et coordination hospitalière — sur une seule plateforme.",
    "login.feat1":        "Dispatch d'ambulance assisté par IA",
    "login.feat2":        "Suivi GPS en direct pour les familles",
    "login.feat3":        "Gestion des lits et ressources hospitalières",
    "login.feat4":        "Routage optimal sur les routes de Tunis",

    // ── DISPATCHER ────────────────────────────────────────────
    "disp.title":         "Vue d'ensemble",
    "disp.network":       "Réseau routier",
    "disp.log":           "Journal des dispatches",
    "disp.hospitals":     "Hôpitaux",
    "disp.emergencies":   "Urgences",
    "disp.unassigned":    "Non assignées",
    "disp.dispatched":    "Dispatchées",
    "disp.avg_eta":       "ETA moyen",
    "disp.active":        "Actives",
    "disp.waiting":       "En attente",
    "disp.en_route":      "En route",
    "disp.minutes":       "Minutes",
    "disp.nodes":         "nœuds",
    "disp.edges":         "arêtes",
    "disp.map_label":     "Carte en direct — Grand Tunis",
    "disp.units":         "unités",
    "disp.active_routes": "routes actives",
    "disp.operator":      "OPÉRATEUR",

    // ── HOSPITAL ─────────────────────────────────────────────
    "hosp.title":         "Ressources Hospitalières",
    "hosp.sub":           "Capacité en temps réel, patients entrants et état des équipements",
    "hosp.incoming":      "Patients entrants",
    "hosp.capacity":      "Capacité hospitalière",
    "hosp.fleet":         "Flotte d'ambulances",
    "hosp.en_route":      "En route",
    "hosp.pending":       "En attente",
    "hosp.in_fleet":      "En flotte",
    "hosp.avg_eta":       "ETA moyen",
    "hosp.alert":         "ambulance(s) en route — préparez les équipes d'accueil",
    "hosp.avg_eta_label": "ETA moyen",
    "hosp.no_patients":   "Aucun patient en route actuellement.",
    "hosp.available":     "● Disponible",
    "hosp.beds_free":     "lits libres",
    "hosp.urban":         "Urbain",
    "hosp.missing_title": "Signaler les ressources manquantes",
    "hosp.missing_sub":   "Cochez chaque élément que votre hôpital n'a PAS disponible aujourd'hui.",
    "hosp.no_missing":    "✓ Aucune ressource manquante signalée aujourd'hui.",
    "hosp.save_report":   "Enregistrer le rapport du jour",
    "hosp.currently_missing": "Actuellement manquant",

    // ── FAMILY TRACKING ───────────────────────────────────────
    "fam.dispatched":     "Ambulance Dépêchée",
    "fam.on_the_way":     "Les secours sont en route pour votre proche",
    "fam.eta_label":      "Arrivée estimée",
    "fam.minutes_away":   "minutes",
    "fam.amb_details":    "🚑 Détails de l'ambulance",
    "fam.unit":           "Unité",
    "fam.emg_type":       "Type d'urgence",
    "fam.severity":       "Gravité",
    "fam.eta":            "ETA",
    "fam.destination":    "Hôpital de destination",
    "fam.case_id":        "Numéro de dossier",
    "fam.timeline":       "📍 Chronologie",
    "fam.received":       "Urgence enregistrée",
    "fam.assigned":       "Ambulance assignée",
    "fam.en_route":       "En route",
    "fam.on_scene":       "Sur les lieux",
    "fam.transporting":   "Transport vers l'hôpital",
    "fam.dispatched_txt": "dépêchée",
    "fam.heading":        "se dirige vers le lieu",
    "fam.no_amb":         "Aucune ambulance assignée",
    "fam.no_amb_sub":     "Toutes les unités répondent à d'autres urgences. Appelez le 197.",
    "fam.locating":       "Localisation de l'unité la plus proche...",
    "fam.stay":           "Veuillez rester sur cette page",
    "fam.arrived":        "Arrivée !",

    // ── INCIDENTS ────────────────────────────────────────────
    "inc.title":          "🚧 Gestion des Incidents Routiers",
    "inc.report":         "🚧 Signaler un problème routier",
    "inc.hint":           "Cliquez sur la carte pour épingler l'emplacement, puis remplissez les détails",
    "inc.type":           "Type d'incident",
    "inc.road_closed":    "Route fermée",
    "inc.construction":   "Travaux",
    "inc.flooded":        "Inondée",
    "inc.damaged":        "Endommagée",
    "inc.fully_blocked":  "Totalement bloquée",
    "inc.works":          "Travaux en cours",
    "inc.water":          "Eau sur la chaussée",
    "inc.broken":         "Surface dégradée",
    "inc.location":       "Localisation (cliquez sur la carte)",
    "inc.click_hint":     "👆 Cliquez sur la carte pour épingler le lieu",
    "inc.description":    "Description",
    "inc.submit":         "🚧 Signaler l'incident",
    "inc.active":         "Incidents actifs",
    "inc.resolved_today": "Résolus aujourd'hui",
    "inc.no_active":      "Aucun incident actif",
    "inc.resolve":        "✓ Résoudre",
    "inc.pin_hint":       "📍 Cliquez pour placer un marqueur",
    "inc.reporting":      "Envoi en cours…",

    // ── ADMIN STAFF ──────────────────────────────────────────
    "admin.title":        "👥 Gestion du Personnel",
    "admin.sub":          "Ajouter ou supprimer des comptes de dispatcheurs. Réservé à l'administrateur.",
    "admin.add":          "➕ Ajouter un dispatcheur",
    "admin.full_name":    "Nom complet",
    "admin.username":     "Nom d'utilisateur",
    "admin.password":     "Mot de passe",
    "admin.create_btn":   "➕ Créer le compte",
    "admin.current":      "🚨 Dispatcheurs actuels",
    "admin.creating":     "Création…",
    "admin.remove":       "🗑 Supprimer",
    "admin.dispatchers":  "dispatcheur(s) enregistré(s)",
  },

  ar: {
    // ── NAV ──────────────────────────────────────────────────
    "nav.brand":          "إسعاف تونس",
    "nav.live":           "مباشر",
    "nav.logout":         "تسجيل الخروج",
    "nav.command":        "قيادة",
    "nav.hospital":       "مستشفى",
    "nav.tracking":       "التتبع المباشر",
    "nav.road_incidents": "🚧 حوادث الطرق",
    "nav.manage_staff":   "👥 إدارة الموظفين",
    "nav.dashboard":      "→ لوحة التحكم",

    // ── LOGIN ─────────────────────────────────────────────────
    "login.welcome":      "مرحباً بعودتك",
    "login.select_role":  "اختر دورك للمتابعة",
    "login.officer":      "ضابط",
    "login.hospital":     "مستشفى",
    "login.family":       "عائلة",
    "login.username":     "اسم المستخدم",
    "login.password":     "كلمة المرور",
    "login.signin":       "→ تسجيل الدخول",
    "login.track":        "→ تتبع فردي من عائلتي",
    "login.new_here":     "جديد هنا؟",
    "login.create_acc":   "إنشاء حساب تتبع",
    "login.have_acc":     "لديك حساب بالفعل؟",
    "login.signin_link":  "تسجيل الدخول",
    "login.full_name":    "الاسم الكامل",
    "login.choose_user":  "اختر اسم مستخدم",
    "login.create_btn":   "→ إنشاء حساب والتتبع",
    "login.case_id":      "رقم حالة الطوارئ",
    "login.hero_title":   "الاستجابة للطوارئ بشكل مبتكر.",
    "login.hero_sub":     "إرسال فوري، تتبع سيارات الإسعاف مباشرةً، وتنسيق مع المستشفيات — كل ذلك في منصة واحدة.",
    "login.feat1":        "إرسال إسعاف بالذكاء الاصطناعي",
    "login.feat2":        "تتبع GPS مباشر للعائلات",
    "login.feat3":        "إدارة أسرّة ومستلزمات المستشفيات",
    "login.feat4":        "تحديد أقصر مسار في تونس",

    // ── DISPATCHER ────────────────────────────────────────────
    "disp.title":         "نظرة عامة على الحالة",
    "disp.network":       "شبكة الطرق",
    "disp.log":           "سجل الإرسال",
    "disp.hospitals":     "المستشفيات",
    "disp.emergencies":   "الطوارئ",
    "disp.unassigned":    "غير مخصصة",
    "disp.dispatched":    "تم الإرسال",
    "disp.avg_eta":       "متوسط وقت الوصول",
    "disp.active":        "نشطة",
    "disp.waiting":       "في الانتظار",
    "disp.en_route":      "في الطريق",
    "disp.minutes":       "دقائق",
    "disp.nodes":         "عقدة",
    "disp.edges":         "حافة",
    "disp.map_label":     "خريطة مباشرة — تونس الكبرى",
    "disp.units":         "وحدات",
    "disp.active_routes": "مسارات نشطة",
    "disp.operator":      "المشغّل",

    // ── HOSPITAL ─────────────────────────────────────────────
    "hosp.title":         "موارد المستشفى",
    "hosp.sub":           "الطاقة الاستيعابية في الوقت الفعلي، المرضى القادمون وحالة المعدات",
    "hosp.incoming":      "المرضى القادمون",
    "hosp.capacity":      "طاقة المستشفى",
    "hosp.fleet":         "أسطول الإسعاف",
    "hosp.en_route":      "في الطريق",
    "hosp.pending":       "في الانتظار",
    "hosp.in_fleet":      "في الأسطول",
    "hosp.avg_eta":       "متوسط الوصول",
    "hosp.alert":         "سيارة إسعاف في الطريق — جهّز فريق الاستقبال",
    "hosp.avg_eta_label": "متوسط وقت الوصول",
    "hosp.no_patients":   "لا يوجد مرضى في الطريق حالياً.",
    "hosp.available":     "● متاح",
    "hosp.beds_free":     "سرير متاح",
    "hosp.urban":         "حضري",
    "hosp.missing_title": "الإبلاغ عن الموارد المفقودة اليوم",
    "hosp.missing_sub":   "ضع علامة على كل عنصر غير متوفر في مستشفاك اليوم.",
    "hosp.no_missing":    "✓ لا موارد مفقودة مُبلَّغ عنها اليوم.",
    "hosp.save_report":   "حفظ تقرير اليوم",
    "hosp.currently_missing": "مفقود حالياً",

    // ── FAMILY TRACKING ───────────────────────────────────────
    "fam.dispatched":     "تم إرسال سيارة الإسعاف",
    "fam.on_the_way":     "المساعدة في طريقها لذويك",
    "fam.eta_label":      "الوصول المتوقع",
    "fam.minutes_away":   "دقائق",
    "fam.amb_details":    "🚑 تفاصيل سيارة الإسعاف",
    "fam.unit":           "الوحدة",
    "fam.emg_type":       "نوع الطوارئ",
    "fam.severity":       "الخطورة",
    "fam.eta":            "وقت الوصول",
    "fam.destination":    "المستشفى المقصود",
    "fam.case_id":        "رقم الحالة",
    "fam.timeline":       "📍 مراحل الاستجابة",
    "fam.received":       "تم تسجيل الطوارئ",
    "fam.assigned":       "تم تخصيص سيارة إسعاف",
    "fam.en_route":       "في الطريق",
    "fam.on_scene":       "في الموقع",
    "fam.transporting":   "نقل إلى المستشفى",
    "fam.dispatched_txt": "تم إرسالها",
    "fam.heading":        "في طريقها إلى الموقع",
    "fam.no_amb":         "لم يتم تخصيص إسعاف بعد",
    "fam.no_amb_sub":     "جميع الوحدات مشغولة بطوارئ أخرى. يرجى الاتصال بـ 197.",
    "fam.locating":       "جارٍ تحديد أقرب وحدة...",
    "fam.stay":           "يرجى البقاء في هذه الصفحة",
    "fam.arrived":        "وصلنا!",

    // ── INCIDENTS ────────────────────────────────────────────
    "inc.title":          "🚧 مركز حوادث الطرق",
    "inc.report":         "🚧 الإبلاغ عن مشكلة طرق",
    "inc.hint":           "انقر على الخريطة لتثبيت الموقع، ثم أدخل التفاصيل",
    "inc.type":           "نوع الحادثة",
    "inc.road_closed":    "طريق مغلق",
    "inc.construction":   "أشغال",
    "inc.flooded":        "فيضان",
    "inc.damaged":        "طريق متضرر",
    "inc.fully_blocked":  "مغلق كلياً",
    "inc.works":          "أشغال جارية",
    "inc.water":          "مياه على الطريق",
    "inc.broken":         "سطح متشقق",
    "inc.location":       "الموقع (انقر على الخريطة)",
    "inc.click_hint":     "👆 انقر في أي مكان على الخريطة لتثبيت الموقع",
    "inc.description":    "وصف",
    "inc.submit":         "🚧 إبلاغ عن حادثة",
    "inc.active":         "الحوادث النشطة",
    "inc.resolved_today": "تم حلها اليوم",
    "inc.no_active":      "لا توجد حوادث نشطة",
    "inc.resolve":        "✓ حل",
    "inc.pin_hint":       "📍 انقر لإسقاط دبوس الحادثة",
    "inc.reporting":      "جارٍ الإرسال…",

    // ── ADMIN STAFF ──────────────────────────────────────────
    "admin.title":        "👥 إدارة الموظفين",
    "admin.sub":          "إضافة أو حذف حسابات المرسلين. يمكن الوصول للمشرف فقط.",
    "admin.add":          "➕ إضافة مرسل جديد",
    "admin.full_name":    "الاسم الكامل",
    "admin.username":     "اسم المستخدم",
    "admin.password":     "كلمة المرور",
    "admin.create_btn":   "➕ إنشاء حساب مرسل",
    "admin.current":      "🚨 المرسلون الحاليون",
    "admin.creating":     "جارٍ الإنشاء…",
    "admin.remove":       "🗑 حذف",
    "admin.dispatchers":  "مرسل(ون) مسجّل(ون)",
  }
};

// ═══════════════════════════════════════════════════════════════
//  CORE ENGINE
// ═══════════════════════════════════════════════════════════════

const I18N = {
  // Current language — read from localStorage or default to 'en'
  current: localStorage.getItem("ems_lang") || "en",

  // Translate a single key
  t(key) {
    return TRANSLATIONS[this.current]?.[key]
        || TRANSLATIONS["en"]?.[key]
        || key;
  },

  // Apply translations to all [data-i18n] elements
  apply() {
    document.querySelectorAll("[data-i18n]").forEach(el => {
      const key = el.getAttribute("data-i18n");
      const target = el.getAttribute("data-i18n-target") || "text";
      const val = this.t(key);
      if (target === "placeholder") {
        el.placeholder = val;
      } else if (target === "title") {
        el.title = val;
      } else {
        el.textContent = val;
      }
    });

    // Handle RTL for Arabic
    const isAr = this.current === "ar";
    document.documentElement.setAttribute("dir", isAr ? "rtl" : "ltr");
    document.documentElement.setAttribute("lang", this.current);

    // Update all lang switcher buttons
    document.querySelectorAll(".lang-btn").forEach(btn => {
      btn.classList.toggle("active", btn.dataset.lang === this.current);
    });
  },

  // Switch language
  set(lang) {
    if (!TRANSLATIONS[lang]) return;
    this.current = lang;
    localStorage.setItem("ems_lang", lang);
    this.apply();
  }
};

// ═══════════════════════════════════════════════════════════════
//  LANGUAGE SWITCHER WIDGET
//  Call insertLangSwitcher() anywhere to inject the floating pill
// ═══════════════════════════════════════════════════════════════

function insertLangSwitcher() {
  // Inject CSS once
  if (!document.getElementById("i18n-style")) {
    const style = document.createElement("style");
    style.id = "i18n-style";
    style.textContent = `
      .lang-switcher {
        display: inline-flex;
        align-items: center;
        gap: 2px;
        background: rgba(255,255,255,0.10);
        border: 1px solid rgba(255,255,255,0.20);
        border-radius: 99px;
        padding: 3px;
      }
      /* Dark background nav version */
      .nav-dark .lang-switcher {
        background: rgba(255,255,255,0.08);
        border-color: rgba(255,255,255,0.15);
      }
      /* Light background nav version */
      .nav-light .lang-switcher {
        background: rgba(13,27,42,0.06);
        border-color: rgba(13,27,42,0.12);
      }
      .lang-btn {
        background: none;
        border: none;
        border-radius: 99px;
        padding: 4px 10px;
        font-size: 11px;
        font-weight: 700;
        cursor: pointer;
        color: rgba(255,255,255,0.6);
        transition: all .2s;
        font-family: inherit;
        letter-spacing: .3px;
      }
      .nav-light .lang-btn {
        color: rgba(13,27,42,0.45);
      }
      .lang-btn:hover {
        color: #fff;
        background: rgba(255,255,255,0.12);
      }
      .nav-light .lang-btn:hover {
        color: #1A2332;
        background: rgba(13,27,42,0.08);
      }
      .lang-btn.active {
        background: rgba(255,255,255,0.90) !important;
        color: #0D1B2A !important;
      }
      .nav-light .lang-btn.active {
        background: #0D1B2A !important;
        color: #fff !important;
      }
    `;
    document.head.appendChild(style);
  }

  // Build the widget HTML
  const widget = document.createElement("div");
  widget.className = "lang-switcher";
  widget.innerHTML = `
    <button class="lang-btn" data-lang="en"  onclick="I18N.set('en')">EN</button>
    <button class="lang-btn" data-lang="fr"  onclick="I18N.set('fr')">FR</button>
    <button class="lang-btn" data-lang="ar"  onclick="I18N.set('ar')">ع</button>
  `;
  return widget;
}

// ═══════════════════════════════════════════════════════════════
//  AUTO-INIT on DOM ready
// ═══════════════════════════════════════════════════════════════
document.addEventListener("DOMContentLoaded", () => {
  I18N.apply();
});