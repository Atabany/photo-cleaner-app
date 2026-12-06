#!/usr/bin/env python3
"""Generate localized landing hubs (/pt/, /it/, /ja/, /ko/, /ru/) and their shared chrome templates."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

HUBS = {
    "pt": {
        "lang": "pt",
        "og_locale": "pt_BR",
        "title": "Photo Cleaner: Limpe Fotos e Libere Espaço no iPhone",
        "desc": "Deslize à esquerda para apagar e à direita para manter: duplicadas, fotos borradas, capturas e vídeos grandes. Tudo no aparelho, sem conta.",
        "skip": "Ir para o conteúdo",
        "nav_guides": "Guias",
        "nav_compare": "Comparar",
        "nav_calc": "Calculadora",
        "nav_about": "Sobre",
        "nav_support": "Suporte",
        "sticky_sub": "Grátis na App Store",
        "sticky_close": "Ocultar barra de download",
        "footer_about": "Photo Cleaner: Swipe Cleanup por Mohamed Elatabany (App Store id 6746700862). Deslize para limpar a galeria do seu iPhone: tudo no aparelho, sem conta e sem envios.",
        "footer_legal": "© 2026 Mohamed Elatabany. Photo Cleaner não é afiliado à Apple Inc. iPhone, iPad, iCloud e App Store são marcas da Apple Inc.",
        "rating_tail": "avaliações na App Store",
        "sr_stars": " de 5 estrelas",
        "l1": "Deslize e",
        "l2": "libere espaço.",
        "lead": "Fotos duplicadas, imagens borradas, capturas de tela e vídeos enormes — um gesto por foto. Nada é apagado até você revisar a Lixeira.",
        "cta_aria": "Baixar Photo Cleaner na App Store",
        "chips": ["Download gratuito", "100% no aparelho", "Sem conta"],
        "dec": ",", "mb": "MB", "gb": "GB",
        "del_": "Apagar", "keep": "Manter", "freed": "liberados",
        "hint": "Experimente: arraste para a esquerda para apagar ou para a direita para manter.",
        "note": "Demonstração com fotos e tamanhos de exemplo",
        "end_h": "Simples e rápido assim.",
        "end_p": "Agora faça o mesmo na sua galeria. Nada é apagado antes de confirmar na Lixeira.",
        "again": "Recomeçar",
        "kinds": {"shot": "Captura", "photo": "Foto", "blur": "Borrada", "video": "Vídeo"},
        "how_h": "Como funciona",
        "steps": [
            ("Deslize", "Revise sua galeria uma foto por vez. Esquerda para apagar, direita para manter."),
            ("Revise na Lixeira", "Tudo que você desliza para a esquerda vai para a Lixeira do app, onde você pode restaurar qualquer item."),
            ("Confirme e libere espaço", "Esvazie a Lixeira, confirme no alerta do iOS e veja quantos GB você liberou.")
        ],
        "feat_h": "O que ocupa espaço no seu iPhone, resolvido",
        "features": [
            ("Duplicadas e semelhantes", "Agrupa fotos idênticas e quase iguais e marca o melhor clique automaticamente."),
            ("Detecção de fotos borradas", "Sinaliza fotos tremidas ou fora de foco localmente no seu aparelho."),
            ("Maiores arquivos primeiro", "Lista vídeos 4K e arquivos pesados por tamanho para liberar gigabytes rapidamente."),
            ("100% privado no aparelho", "Sem conta, sem anúncios e sem enviar suas fotos para servidores. Funciona offline.")
        ],
        "faq_h": "Perguntas frequentes",
        "faqs": [
            ("O Photo Cleaner é gratuito?", "Sim. O download é gratuito e inclui 100 exclusões gratuitas (cota única). O Photo Cleaner Pro oferece assinatura ou compra única vitalícia."),
            ("O app envia minhas fotos para algum servidor?", "Não. Toda a análise de duplicadas, fotos borradas e vídeos acontece no seu iPhone ou iPad, sem conta e sem anúncios."),
            ("As fotos são apagadas na hora ao deslizar?", "Não. Deslizar para a esquerda envia a foto para a Lixeira do app. Só depois de confirmar no iOS os itens vão para Apagados do app Fotos por 30 dias.")
        ],
        "facts_h": "Photo Cleaner em resumo",
        "facts_p": "Photo Cleaner: Swipe Cleanup é um app para iPhone e iPad de Mohamed Elatabany (iOS 17+). 100 exclusões gratuitas (cota única), com plano Pro por assinatura ou compra única vitalícia. 100% no aparelho.",
        "dt_dev": "Desenvolvedor", "dt_plat": "Plataforma", "dd_plat": "iPhone e iPad, iOS 17 ou posterior",
        "dt_priv": "Privacidade", "dd_priv": "100% no aparelho, sem conta, sem envios",
        "dt_rate": "Avaliação", "dd_rate": "4,6★ na App Store, com 123 avaliações no mundo todo",
        "guides_h": "Guias e ferramentas (em inglês)",
    },
    "it": {
        "lang": "it",
        "og_locale": "it_IT",
        "title": "Photo Cleaner: Libera Spazio e Pulisci Foto su iPhone",
        "desc": "Scorri a sinistra per eliminare e a destra per tenere: duplicati, foto sfocate, screenshot e video pesanti. Tutto sul dispositivo, senza account.",
        "skip": "Vai al contenuto",
        "nav_guides": "Guide",
        "nav_compare": "Confronta",
        "nav_calc": "Calcolatore",
        "nav_about": "Info",
        "nav_support": "Supporto",
        "sticky_sub": "Gratis su App Store",
        "sticky_close": "Nascondi barra di download",
        "footer_about": "Photo Cleaner: Swipe Cleanup di Mohamed Elatabany (App Store id 6746700862). Scorri per fare spazio nella tua libreria foto iPhone: tutto sul dispositivo, senza account.",
        "footer_legal": "© 2026 Mohamed Elatabany. Photo Cleaner non è affiliato ad Apple Inc. iPhone, iPad, iCloud e App Store sono marchi di Apple Inc.",
        "rating_tail": "valutazioni su App Store",
        "sr_stars": " stelle su 5",
        "l1": "Scorri e",
        "l2": "libera spazio.",
        "lead": "Duplicati, foto sfocate, screenshot e video enormi: un gesto per foto. Nulla viene eliminato finché non controlli il Cestino.",
        "cta_aria": "Scarica Photo Cleaner su App Store",
        "chips": ["Download gratuito", "100% sul dispositivo", "Nessun account"],
        "dec": ",", "mb": "MB", "gb": "GB",
        "del_": "Elimina", "keep": "Tieni", "freed": "liberati",
        "hint": "Provalo: trascina a sinistra per eliminare, a destra per tenere.",
        "note": "Demo con foto e dimensioni di esempio",
        "end_h": "Veloce così.",
        "end_p": "Ora fallo con la tua libreria. Nulla viene eliminato prima della tua conferma nel Cestino.",
        "again": "Ricomincia",
        "kinds": {"shot": "Screenshot", "photo": "Foto", "blur": "Sfocata", "video": "Video"},
        "how_h": "Come funziona",
        "steps": [
            ("Scorri", "Rivedi le foto una alla volta: sinistra per eliminare, destra per tenere."),
            ("Controlla il Cestino", "Ogni scarto finisce nel Cestino dell'app, dove puoi recuperare ciò che vuoi."),
            ("Conferma e libera spazio", "Svuota il Cestino, conferma su iOS e vedi subito quanti GB hai recuperato.")
        ],
        "feat_h": "Tutto ciò che riempie il rullino, in un'unica app",
        "features": [
            ("Duplicati e foto simili", "Raggruppa copie esatte e scatti simili segnalando automaticamente la foto migliore."),
            ("Rilevamento foto sfocate", "Individua scatti mossi o fuori fuoco direttamente sul tuo iPhone."),
            ("File più grandi", "Ordina i video 4K e i file più pesanti per dimensione per liberare gigabyte in fretta."),
            ("100% privato sul dispositivo", "Nessun account, nessuna pubblicità, nessun caricamento su server esterni.")
        ],
        "faq_h": "Domande frequenti",
        "faqs": [
            ("Photo Cleaner è gratuito?", "Sì. Il download è gratuito con 100 eliminazioni gratis (una tantum). Photo Cleaner Pro offre abbonamenti o acquisto unico a vita."),
            ("L'app carica le mie foto online?", "No. Tutta l'analisi avviene localmente su iPhone o iPad e funziona offline, senza account."),
            ("Le foto spariscono subito quando scorro a sinistra?", "No. Vanno prima nel Cestino dell'app; dopo la conferma di iOS restano in Eliminati di recente per 30 giorni.")
        ],
        "facts_h": "Photo Cleaner in breve",
        "facts_p": "Photo Cleaner: Swipe Cleanup è un'app per iPhone e iPad di Mohamed Elatabany (iOS 17+). 100 eliminazioni gratuite una tantum, con Pro in abbonamento o acquisto unico a vita.",
        "dt_dev": "Sviluppatore", "dt_plat": "Piattaforma", "dd_plat": "iPhone e iPad, iOS 17 o successivo",
        "dt_priv": "Privacy", "dd_priv": "100% sul dispositivo, nessun account, nessun upload",
        "dt_rate": "Valutazione", "dd_rate": "4,6★ su App Store, da 123 valutazioni nel mondo",
        "guides_h": "Guide e strumenti (in inglese)",
    },
    "ja": {
        "lang": "ja",
        "og_locale": "ja_JP",
        "title": "写真クリーナー：スワイプで重複写真削除＆容量確保",
        "desc": "左スワイプで削除、右で残す。重複写真・ピンボケ・スクショ・大きな動画を端末内で安全に整理。アカウント不要、買い切りプラン対応。",
        "skip": "本文へ移動",
        "nav_guides": "ガイド",
        "nav_compare": "比較",
        "nav_calc": "容量計算",
        "nav_about": "開発者",
        "nav_support": "サポート",
        "sticky_sub": "App Storeで無料ダウンロード",
        "sticky_close": "ダウンロードバーを閉じる",
        "footer_about": "写真クリーナー：重複を削除 (Photo Cleaner: Swipe Cleanup) — 開発：Mohamed Elatabany (App Store ID 6746700862)。アカウント不要・完全端末内処理。",
        "footer_legal": "© 2026 Mohamed Elatabany. Apple Inc.とは無関係です。iPhone、iPad、iCloud、App StoreはApple Inc.の商標です。",
        "rating_tail": "件のApp Store評価",
        "sr_stars": "（5点満点）",
        "l1": "スワイプで整理、",
        "l2": "空き容量を確保。",
        "lead": "重複写真、ブレた写真、スクショ、大きな4K動画を1枚ずつスワイプ。ゴミ箱で確認するまで写真は削除されません。",
        "cta_aria": "App Storeから写真クリーナーをダウンロード",
        "chips": ["無料ダウンロード", "完全端末内処理", "アカウント不要"],
        "dec": ".", "mb": "MB", "gb": "GB",
        "del_": "削除", "keep": "残す", "freed": "解放",
        "hint": "お試しデモ：左にスワイプで削除、右にスワイプで残します。",
        "note": "サンプル写真と容量によるデモ",
        "end_h": "こんなに速く整理できます。",
        "end_p": "実際のカメラロールでも同じ操作。ゴミ箱で確認するまで削除されません。",
        "again": "もう一度試す",
        "kinds": {"shot": "スクショ", "photo": "写真", "blur": "ピンボケ", "video": "動画"},
        "how_h": "使い方は3ステップ",
        "steps": [
            ("スワイプで仕分け", "写真を1枚ずつ見て、不要なら左、残すなら右へスワイプ。"),
            ("ゴミ箱で最終確認", "左スワイプした写真はアプリ内のゴミ箱へ移動。必要な写真はすぐ戻せます。"),
            ("確認して容量解放", "iOSの確認後に削除され、写真アプリの「最近削除した項目」に30日間保管されます。")
        ],
        "feat_h": "iPhoneの容量不足をまとめて解消",
        "features": [
            ("重複・類似写真の自動グループ化", "似た写真をまとめ、ベストショットを自動でマークします。"),
            ("ピンボケ・手ブレ検出", "端末内解析でブレた写真を素早くリストアップ。"),
            ("大きな動画・ファイル順", "容量の大きい4K動画から順に整理して一気にギガ単位で空き容量を確保。"),
            ("完全オフライン・高プライバシー", "アカウント不要、広告なし。写真が外部サーバーに送信されることはありません。")
        ],
        "faq_h": "よくある質問",
        "faqs": [
            ("無料で使えますか？", "はい。ダウンロード無料、初回100枚まで無料で削除できます。無制限のProはサブスクリプションに加え、買い切り（ライフタイム）プランも選べます。"),
            ("写真が外部サーバーにアップロードされますか？", "いいえ。すべての解析はiPhone・iPad端末内で完結し、オフラインでも動作します。"),
            ("左にスワイプした瞬間に消えますか？", "いいえ。アプリ内のゴミ箱に一時保管され、iOSの削除確認を経て「最近削除した項目」に30日間残ります。")
        ],
        "facts_h": "写真クリーナーの概要",
        "facts_p": "Photo Cleaner: Swipe CleanupはMohamed Elatabany開発のiPhone/iPad向け写真整理アプリ（iOS 17以降）。100枚まで無料削除、Proはサブスクと買い切りに対応。",
        "dt_dev": "開発者", "dt_plat": "対応端末", "dd_plat": "iPhone・iPad（iOS 17以降）",
        "dt_priv": "プライバシー", "dd_priv": "完全端末内処理、アカウント不要、アップロードなし",
        "dt_rate": "評価", "dd_rate": "App Store で 4.6★（世界中で 123 件の評価）",
        "guides_h": "ガイドと計算ツール（英語）",
    },
    "ko": {
        "lang": "ko",
        "og_locale": "ko_KR",
        "title": "사진 클리너: 스와이프로 중복 사진 삭제 및 용량 확보",
        "desc": "왼쪽 스와이프로 삭제, 오른쪽으로 보관. 중복 사진·흐린 사진·스크린샷·대용량 동영상을 기기 내에서 안전하게 정리하세요. 평생 이용권 지원.",
        "skip": "본문으로 이동",
        "nav_guides": "가이드",
        "nav_compare": "비교",
        "nav_calc": "용량 계산기",
        "nav_about": "소개",
        "nav_support": "지원",
        "sticky_sub": "App Store에서 무료 다운로드",
        "sticky_close": "다운로드 바 닫기",
        "footer_about": "사진 클리너: 중복 삭제 (Photo Cleaner: Swipe Cleanup) — 개발: Mohamed Elatabany (App Store ID 6746700862). 계정 불필요, 100% 기기 내 처리.",
        "footer_legal": "© 2026 Mohamed Elatabany. Apple Inc.와 제휴 관계가 아닙니다. iPhone, iPad, iCloud 및 App Store는 Apple Inc.의 상표입니다.",
        "rating_tail": "개 App Store 평가",
        "sr_stars": "점 (5점 만점)",
        "l1": "스와이프로 빠르게,",
        "l2": "저장 공간 확보.",
        "lead": "중복 사진, 흐린 사진, 스크린샷, 큰 4K 동영상을 한 번의 스와이프로 정리하세요. 휴지통에서 확인하기 전까지는 삭제되지 않습니다.",
        "cta_aria": "App Store에서 사진 클리너 다운로드",
        "chips": ["무료 다운로드", "100% 기기 내 처리", "계정 불필요"],
        "dec": ".", "mb": "MB", "gb": "GB",
        "del_": "삭제", "keep": "보관", "freed": "확보",
        "hint": "체험해 보세요: 왼쪽으로 드래그하면 삭제, 오른쪽으로 드래그하면 보관합니다.",
        "note": "샘플 사진과 용량으로 체험하는 데모",
        "end_h": "이렇게 빠릅니다.",
        "end_p": "이제 내 사진첩을 정리해 보세요. 휴지통에서 확인하기 전에는 아무것도 삭제되지 않습니다.",
        "again": "다시 해보기",
        "kinds": {"shot": "스크린샷", "photo": "사진", "blur": "흐림", "video": "동영상"},
        "how_h": "3단계로 끝내는 사진 정리",
        "steps": [
            ("스와이프", "사진을 한 장씩 보며 왼쪽은 삭제, 오른쪽은 보관으로 빠르게 결정하세요."),
            ("휴지통 검토", "왼쪽으로 넘긴 항목은 앱 내 휴지통에 보관되어 실수한 사진을 바로 복구할 수 있습니다."),
            ("확인 및 용량 확보", "iOS 확인 후 삭제되며 사진 앱의 최근 삭제된 항목에서 30일간 안전하게 보관됩니다.")
        ],
        "feat_h": "아이폰 용량을 차지하는 모든 항목을 한곳에서",
        "features": [
            ("중복 및 비슷한 사진 묶기", "비슷한 구도의 사진들을 자동으로 묶어 가장 잘 나온 한 장을 표시합니다."),
            ("흐린 사진 자동 감지", "초점이 맞지 않거나 흔들린 사진을 기기 내에서 빠르게 찾아냅니다."),
            ("대용량 파일 우선 정리", "용량이 큰 4K 동영상부터 크기순으로 정리해 기가바이트 단위로 공간을 확보합니다."),
            ("완벽한 오프라인 개인정보 보호", "계정 가입, 광고, 사진 서버 업로드가 전혀 없습니다.")
        ],
        "faq_h": "자주 묻는 질문",
        "faqs": [
            ("사진 클리너는 무료인가요?", "네. 무료로 다운로드해 100장까지 무료 삭제를 체험할 수 있습니다. 무제한 Pro는 구독 또는 1회 결제 평생 이용권을 선택할 수 있습니다."),
            ("내 사진이 외부 서버로 업로드되나요?", "아니요. 모든 분석은 iPhone 및 iPad 기기 내부에서 오프라인으로 처리됩니다."),
            ("왼쪽으로 밀면 바로 영구 삭제되나요?", "아니요. 먼저 앱 내 휴지통에 모이며, iOS 삭제 확인 후에도 사진 앱의 최근 삭제된 항목에 30일간 유지됩니다.")
        ],
        "facts_h": "사진 클리너 한눈에 보기",
        "facts_p": "Photo Cleaner: Swipe Cleanup은 Mohamed Elatabany가 개발한 iPhone·iPad 사진 정리 앱(iOS 17+)입니다. 무료 삭제 100회 제공, Pro 구독 및 평생 이용권 지원.",
        "dt_dev": "개발자", "dt_plat": "지원 기기", "dd_plat": "iPhone 및 iPad (iOS 17 이상)",
        "dt_priv": "개인정보", "dd_priv": "100% 기기 내 처리, 계정 불필요, 업로드 없음",
        "dt_rate": "평점", "dd_rate": "App Store 평점 4.6★ (전 세계 123개 평가)",
        "guides_h": "가이드 및 계산기 (영문)",
    },
    "ru": {
        "lang": "ru",
        "og_locale": "ru_RU",
        "title": "Чистка фото на iPhone: удалить дубликаты и освободить память",
        "desc": "Смахните влево, чтобы удалить, вправо — чтобы оставить. Дубликаты, размытые фото, скриншоты и большие видео. Всё на устройстве, без аккаунта.",
        "skip": "Перейти к содержимому",
        "nav_guides": "Гайды",
        "nav_compare": "Сравнение",
        "nav_calc": "Калькулятор",
        "nav_about": "О проекте",
        "nav_support": "Поддержка",
        "sticky_sub": "Бесплатно в App Store",
        "sticky_close": "Скрыть панель загрузки",
        "footer_about": "Чистка фото: удалить дубликаты (Photo Cleaner: Swipe Cleanup), разработчик Mohamed Elatabany (App Store ID 6746700862). 100% на устройстве, без аккаунта.",
        "footer_legal": "© 2026 Mohamed Elatabany. Не связано с Apple Inc. iPhone, iPad, iCloud и App Store — товарные знаки Apple Inc.",
        "rating_tail": "оценок в App Store",
        "sr_stars": " из 5 звёзд",
        "l1": "Смахните лишнее.",
        "l2": "Освободите память.",
        "lead": "Дубликаты, размытые кадры, скриншоты и тяжёлые 4K-видео — одно движение на фото. Ничего не удаляется до проверки в Корзине.",
        "cta_aria": "Скачать Photo Cleaner в App Store",
        "chips": ["Бесплатная загрузка", "100% на устройстве", "Без аккаунта"],
        "dec": ",", "mb": "МБ", "gb": "ГБ",
        "del_": "Удалить", "keep": "Оставить", "freed": "свободно",
        "hint": "Попробуйте: тяните фото влево для удаления, вправо — чтобы оставить.",
        "note": "Демо с тестовыми фото и размерами",
        "end_h": "Вот насколько это быстро.",
        "end_p": "Теперь разберите свою галерею. Ничего не удаляется до подтверждения в Корзине.",
        "again": "Начать заново",
        "kinds": {"shot": "Скриншот", "photo": "Фото", "blur": "Размытое", "video": "Видео"},
        "how_h": "Как это работает",
        "steps": [
            ("Свайпайте", "Листайте снимки по одному: влево — в корзину, вправо — оставить."),
            ("Проверьте Корзину", "Все отмеченные фото ждут в Корзине приложения, любое можно вернуть."),
            ("Подтвердите удаление", "Очистите Корзину, подтвердите в iOS и увидите, сколько ГБ освободилось.")
        ],
        "feat_h": "Всё, что забивает память iPhone, в одном месте",
        "features": [
            ("Дубликаты и похожие кадры", "Группирует одинаковые и похожие снимки и автоматически отмечает лучший."),
            ("Поиск размытых фото", "Находит смазанные и нечёткие кадры локально прямо на устройстве."),
            ("Самые большие видео", "Сортирует тяжёлые 4K-ролики по размеру для быстрого освобождения гигабайтов."),
            ("Приватность на устройстве", "Без регистрации, без рекламы и без загрузки ваших фото на сторонние серверы.")
        ],
        "faq_h": "Частые вопросы",
        "faqs": [
            ("Приложение бесплатное?", "Да. Загрузка бесплатна, доступно 100 бесплатных удалений (единоразово). Pro можно открыть по подписке или разовой покупкой навсегда."),
            ("Загружает ли приложение мои фото в интернет?", "Нет. Весь анализ проходит локально на iPhone или iPad и работает офлайн, без аккаунта."),
            ("Фотографии удаляются сразу после свайпа влево?", "Нет. Сначала они попадают в Корзину приложения, а после подтверждения iOS хранятся ещё 30 дней в «Недавно удалённых».")
        ],
        "facts_h": "О Photo Cleaner кратко",
        "facts_p": "Photo Cleaner: Swipe Cleanup — приложение для iPhone и iPad от Mohamed Elatabany (iOS 17+). 100 бесплатных удалений, Pro по подписке или разовая покупка навсегда.",
        "dt_dev": "Разработчик", "dt_plat": "Платформа", "dd_plat": "iPhone и iPad, iOS 17 и выше",
        "dt_priv": "Приватность", "dd_priv": "100% на устройстве, без аккаунта и загрузок",
        "dt_rate": "Оценка", "dd_rate": "4,6★ в App Store по 123 оценкам по всему миру",
        "guides_h": "Руководства и калькуляторы (на английском)",
    },
}

CARDS = [
    ("cat", "photo", 3.1),
    ("receipt", "shot", 1.2),
    ("blurry", "blur", 2.6),
    ("lake", "photo", 4.4),
    ("video", "video", 412),
]

TRASH = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16M9.5 7V4.8h5V7M6.5 7l.9 12.2c.1 1 .9 1.8 1.9 1.8h5.4c1 0 1.8-.8 1.9-1.8L17.5 7M10 11v6M14 11v6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HEART = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 20.3s-7.8-4.6-7.8-10.3A4.4 4.4 0 0 1 12 7.3a4.4 4.4 0 0 1 7.8 2.7c0 5.7-7.8 10.3-7.8 10.3z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M3 1.8v8.4L10 6z" fill="currentColor"/></svg>'


def fmt_mb(mb, h):
    s = (f"{mb:.1f}" if mb < 10 else f"{mb:.0f}").replace(".", h["dec"])
    return f"{s} {h['mb']}"


def write_chrome(code, h):
    tpl = f"""<!-- Shared page chrome for {code}/ landing hub -->

<!-- block:head -->
<meta name="theme-color" content="#0B1024">
<link rel="icon" type="image/png" sizes="32x32" href="{{root}}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{{root}}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{{root}}assets/style.css?v=8">
<!-- /block:head -->

<!-- block:header -->
<a class="skip" href="#main">{h['skip']}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{{root}}{code}/index.html"><img src="{{root}}assets/app-icon-180.webp" width="32" height="32" alt=""><span>Photo Cleaner</span></a>
    <nav class="site-nav" aria-label="Main">
      <ul>
        <li><a href="{{root}}index.html#guides">{h['nav_guides']}</a></li>
        <li class="nav-md"><a href="{{root}}compare/best-photo-cleaner-apps-iphone.html">{h['nav_compare']}</a></li>
        <li class="nav-lg"><a href="{{root}}tools/storage-calculator.html">{h['nav_calc']}</a></li>
        <li class="nav-lg"><a href="{{root}}about.html">{h['nav_about']}</a></li>
        <li class="nav-md"><a href="{{root}}support.html">{h['nav_support']}</a></li>
      </ul>
    </nav>
    <a class="store-badge-sm" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={{ct}}&amp;mt=8"><img src="{{root}}assets/app-store-badge.svg" width="120" height="40" alt="Download on the App Store"></a>
  </div>
</header>
<!-- /block:header -->

<!-- block:footer -->
<div class="sticky-cta">
  <img class="sticky-icon" src="{{root}}assets/app-icon-180.webp" width="40" height="40" alt="">
  <p class="sticky-text"><strong>Photo Cleaner</strong><span>{h['sticky_sub']}</span></p>
  <a class="sticky-badge" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={{ct}}&amp;mt=8"><img src="{{root}}assets/app-store-badge.svg" width="120" height="40" alt="{h['cta_aria']}"></a>
  <button class="sticky-close" type="button" aria-label="{h['sticky_close']}" hidden><svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3.5 3.5l9 9m0-9l-9 9" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
</div>
<footer class="site-footer">
  <div class="wrap">
    <div class="cols">
      <div class="footer-brand">
        <a class="brand" href="{{root}}{code}/index.html"><img src="{{root}}assets/app-icon-180.webp" width="32" height="32" alt="" loading="lazy" decoding="async"><span>Photo Cleaner</span></a>
        <p class="muted small">{h['footer_about']}</p>
        <a class="store-badge-sm" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={{ct}}&amp;mt=8"><img src="{{root}}assets/app-store-badge.svg" width="120" height="40" alt="Download on the App Store" loading="lazy" decoding="async"></a>
      </div>
      <nav aria-label="{h['nav_guides']}">
        <h2>{h['nav_guides']}</h2>
        <ul>
          <li><a href="{{root}}guides/delete-duplicate-photos-iphone.html">Delete duplicate photos (EN)</a></li>
          <li><a href="{{root}}guides/free-up-iphone-storage-photos.html">Free up iPhone storage (EN)</a></li>
          <li><a href="{{root}}guides/delete-blurry-photos-iphone.html">Delete blurry photos (EN)</a></li>
          <li><a href="{{root}}guides/find-large-videos-iphone.html">Find large videos (EN)</a></li>
          <li><a href="{{root}}guides/are-iphone-cleaner-apps-safe.html">Are cleaner apps safe? (EN)</a></li>
        </ul>
      </nav>
      <nav aria-label="{h['nav_compare']}">
        <h2>{h['nav_compare']}</h2>
        <ul>
          <li><a href="{{root}}compare/best-photo-cleaner-apps-iphone.html">Best photo cleaner apps (EN)</a></li>
          <li><a href="{{root}}compare/photo-cleaner-apps-one-time-purchase.html">One-time purchase apps (EN)</a></li>
          <li><a href="{{root}}compare/clever-cleaner-alternative.html">Clever Cleaner alternative (EN)</a></li>
          <li><a href="{{root}}compare/cleanup-app-alternative.html">Cleanup alternative (EN)</a></li>
        </ul>
      </nav>
      <nav aria-label="{h['nav_about']}">
        <h2>{h['nav_about']}</h2>
        <ul>
          <li><a href="{{root}}{code}/index.html">Home</a></li>
          <li><a href="{{root}}tools/photo-cleanup-simulator.html">{h['nav_calc']}</a></li>
          <li><a href="{{root}}about.html">{h['nav_about']}</a></li>
          <li><a href="{{root}}support.html">{h['nav_support']}</a></li>
          <li><a href="{{root}}privacy.html">Privacy Policy (EN)</a></li>
          <li><a href="{{root}}terms.html">Terms of Use (EN)</a></li>
        </ul>
      </nav>
    </div>
    {{langs}}
    <p class="legal">{h['footer_legal']}</p>
  </div>
</footer>
<script src="{{root}}assets/main.js?v=7" defer></script>
<!-- /block:footer -->
"""
    (ROOT / "_ops" / "chrome" / f"{code}.html").write_text(tpl, encoding="utf-8")


def write_hub(code, h):
    ct = f"web-{code}-home"
    units = f"{h['mb']}|{h['gb']}|{h['dec']}"
    cards_html = []
    for i, (nm, kind, mb) in enumerate(CARDS):
        load = ' fetchpriority="high"' if i == 0 else ' loading="lazy"'
        vid = f'<span class="dvid">{PLAY}1:12</span>' if kind == "video" else ""
        cards_html.append(
            f'      <li class="dcard" data-mb="{mb}"><img src="../assets/deck/{nm}-600.webp" width="600" height="800"{load} decoding="async" alt="{h["kinds"][kind]}">'
            f'{vid}<span class="dchip">{h["kinds"][kind]} · <b>{fmt_mb(mb, h)}</b></span>'
            f'<span class="stamp stamp-del" aria-hidden="true">{TRASH}<span>{h["del_"]}</span></span>'
            f'<span class="stamp stamp-keep" aria-hidden="true">{HEART}<span>{h["keep"]}</span></span></li>'
        )
    chips_html = "".join(f"<li>{c}</li>" for c in h["chips"])
    steps_html = "".join(f'<li class="card"><h3>{t}</h3><p>{p}</p></li>' for t, p in h["steps"])
    feats_html = "".join(f'<div class="card"><h3>{t}</h3><p>{p}</p></div>' for t, p in h["features"])
    faqs_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in h["faqs"])
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "MobileApplication",
                "name": "Photo Cleaner: Swipe Cleanup",
                "alternateName": "Photo Cleaner",
                "description": h["desc"],
                "operatingSystem": "iOS 17.0 or later",
                "applicationCategory": "UtilitiesApplication",
                "url": f"https://getphotocleaner.com/{code}/",
                "downloadUrl": "https://apps.apple.com/app/id6746700862",
                "installUrl": "https://apps.apple.com/app/id6746700862",
                "image": "https://getphotocleaner.com/assets/icon-512.png",
                "inLanguage": code,
                "softwareVersion": "2.7.0",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                "aggregateRating": {
                    "@type": "AggregateRating",
                    "ratingValue": "4.6",
                    "ratingCount": "123",
                    "bestRating": "5",
                    "worstRating": "1",
                },
                "featureList": [f[0] for f in h["features"]],
                "author": {"@type": "Person", "name": "Mohamed Elatabany", "url": "https://getphotocleaner.com/about.html"},
                "sameAs": ["https://apps.apple.com/app/id6746700862"],
            },
            {
                "@type": "FAQPage",
                "inLanguage": code,
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in h["faqs"]
                ],
            },
        ],
    }
    avg_disp = "4,6" if h["dec"] == "," else "4.6"
    page = f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{h['title']}</title>
<meta name="description" content="{h['desc']}">
<link rel="canonical" href="https://getphotocleaner.com/{code}/">
<!-- hreflang -->
<!-- /hreflang -->
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="apple-itunes-app" content="app-id=6746700862">
<meta name="author" content="Mohamed Elatabany">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Photo Cleaner">
<meta property="og:title" content="{h['title']}">
<meta property="og:description" content="{h['desc']}">
<meta property="og:url" content="https://getphotocleaner.com/{code}/">
<meta property="og:image" content="https://getphotocleaner.com/assets/og-2026-11.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{h['og_locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{h['title']}">
<meta name="twitter:description" content="{h['desc']}">
<meta name="twitter:image" content="https://getphotocleaner.com/assets/og-2026-11.png">
<!-- chrome:head -->
<!-- /chrome:head -->
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, indent=1)}</script>
</head>
<body>
<!-- chrome:header -->
<!-- /chrome:header -->
<main id="main">
<div class="wrap">
<section class="hero" aria-labelledby="hero-h">
  <div class="hero-copy">
    <a class="rating-pill" href="#faq"><span class="stars" aria-hidden="true">★<span class="stars-more">★★★★</span></span> <span><strong class="r-avg">{avg_disp}</strong><span class="sr-only">{h['sr_stars']}</span> · <span class="r-count">123</span> {h['rating_tail']}</span></a>
    <h1 id="hero-h"><span class="kicker">Photo Cleaner: Swipe Cleanup</span> <span class="h1-a">{h['l1']}</span> <span class="h1-b">{h['l2']}</span></h1>
    <p class="lead hero-lead">{h['lead']}</p>
    <div class="hero-cta">
      <a class="store-cta" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="{h['cta_aria']}"><img class="store-icon" src="../assets/app-icon-180.webp" width="56" height="56" alt="Photo Cleaner"><img class="store-badge" src="../assets/app-store-badge.svg" width="150" height="50" alt="Download on the App Store"></a>
    </div>
    <ul class="chips hero-chips">{chips_html}</ul>
  </div>
  <div class="deck-area">
    <div class="deck" data-deck data-units="{units}" data-freed="{h['freed']}" role="group" aria-label="{h['note']}">
      <ul class="deck-cards">
{chr(10).join(cards_html)}
      </ul>
      <div class="dend" hidden>
        <p class="dend-n"><strong class="freed-total">0 {h['mb']}</strong> {h['freed']}</p>
        <h2 class="dend-h">{h['end_h']}</h2>
        <p class="dend-p">{h['end_p']}</p>
        <a class="store-cta" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="{h['cta_aria']}"><img class="store-icon" src="../assets/app-icon-180.webp" width="48" height="48" alt="Photo Cleaner" loading="lazy" decoding="async"><img class="store-badge" src="../assets/app-store-badge.svg" width="144" height="48" alt="Download on the App Store"></a>
        <button class="dagain" type="button">{h['again']}</button>
      </div>
    </div>
    <div class="deck-controls" hidden>
      <button class="dbtn dbtn-del" type="button" aria-label="{h['del_']}">{TRASH}</button>
      <p class="freed"><strong class="freed-n">0 {h['mb']}</strong> <span>{h['freed']}</span></p>
      <span class="sr-only" aria-live="polite" data-live></span>
      <button class="dbtn dbtn-keep" type="button" aria-label="{h['keep']}">{HEART}</button>
    </div>
    <p class="deck-hint" hidden>{h['hint']}</p>
    <p class="deck-note">{h['note']}</p>
  </div>
</section>

<section class="section" id="how" aria-labelledby="how-h">
  <div class="section-head"><h2 id="how-h">{h['how_h']}</h2></div>
  <ol class="grid grid-3 how">{steps_html}</ol>
</section>

<section class="section" id="features" aria-labelledby="feat-h">
  <div class="section-head"><h2 id="feat-h">{h['feat_h']}</h2></div>
  <div class="grid grid-2">{feats_html}</div>
</section>

<section class="section" id="faq" aria-labelledby="faq-h">
  <div class="section-head"><h2 id="faq-h">{h['faq_h']}</h2></div>
  {faqs_html}
</section>

<section class="section" id="guides" aria-labelledby="guides-h">
  <div class="section-head"><h2 id="guides-h">{h['guides_h']}</h2></div>
  <div class="grid grid-3">
    <a class="card guide-card" href="../guides/delete-duplicate-photos-iphone.html"><h3>Delete duplicate photos on iPhone</h3><p>Built-in Duplicates album plus similar-shot cleanup.</p></a>
    <a class="card guide-card" href="../tools/photo-cleanup-simulator.html"><h3>Photo cleanup savings simulator</h3><p>Estimate GB freed and try the swipe simulator locally.</p></a>
    <a class="card guide-card" href="../compare/best-photo-cleaner-apps-iphone.html"><h3>Best photo cleaner apps (2026)</h3><p>Honest comparison of Apple Photos, Photo Cleaner, Swipewipe, Slidebox, Cleanup &amp; Clever Cleaner.</p></a>
  </div>
</section>

<aside class="facts" aria-labelledby="facts-h">
  <h2 id="facts-h">{h['facts_h']}</h2>
  <p>{h['facts_p']}</p>
  <dl>
    <dt>{h['dt_dev']}</dt><dd>Mohamed Elatabany</dd>
    <dt>{h['dt_plat']}</dt><dd>{h['dd_plat']}</dd>
    <dt>{h['dt_priv']}</dt><dd>{h['dd_priv']}</dd>
    <dt>{h['dt_rate']}</dt><dd>{h['dd_rate']}</dd>
  </dl>
  <a class="store-cta" href="https://apps.apple.com/app/apple-store/id6746700862?pt=127826363&amp;ct={ct}&amp;mt=8" aria-label="{h['cta_aria']}"><img class="store-icon" src="../assets/apple-touch-icon.png" width="56" height="56" alt="Photo Cleaner"><img class="store-badge" src="../assets/app-store-badge.svg" width="150" height="50" alt="Download on the App Store"></a>
</aside>
</div>
</main>
<!-- chrome:footer -->
<!-- /chrome:footer -->
</body>
</html>
"""
    d = ROOT / code
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page, encoding="utf-8")


def main():
    for code, h in HUBS.items():
        assert len(h["title"]) <= 60, f"{code} title too long ({len(h['title'])})"
        assert len(h["desc"]) <= 155, f"{code} desc too long ({len(h['desc'])})"
        write_chrome(code, h)
        write_hub(code, h)
        print(f"wrote {code}/index.html and _ops/chrome/{code}.html")


if __name__ == "__main__":
    main()
