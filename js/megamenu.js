/* ============================================================
   PetLogic v2 — 導覽引擎（Mega Panel / 分類 chips / 分類目錄 Drawer）
   資料驅動、單檔注入；不改動任何既有網址與檔案結構。
   分類架構：大類（100/200/…）→ 主題群（110/120/…）→ 文章
   ============================================================ */
(function () {
  "use strict";
  if (window.__plNavLoaded) return;
  window.__plNavLoaded = true;

  var DATA = [{"code":"100","name":"貓行為實驗室","icon":"🐱","page":"cat-behavior-lab.html","groups":[{"code":"110","name":"行為訊號與溝通","posts":[{"t":"貓咪尾巴姿勢：12種尾巴語言解讀","h":"posts/post-013.html"},{"t":"貓咪慢眨眼是在說我愛你嗎？表情行為學","h":"posts/post-016.html"},{"t":"貓咪為什麼會把東西撥下桌？狩獵本能解析","h":"posts/post-017.html"},{"t":"貓咪為什麼喜歡聞你的鞋子？嗅覺行為解析","h":"posts/post-020.html"}]},{"code":"120","name":"本能與空間利用","posts":[{"t":"貓咪為什麼會踩奶？行為學解析","h":"posts/post-012.html"},{"t":"貓咪為什麼喜歡鑽紙箱？空間偏好心理學","h":"posts/post-014.html"},{"t":"貓咪夜間跑酷：為什麼凌晨3點最活躍","h":"posts/post-015.html"}]},{"code":"130","name":"情緒、獨處與多貓關係","posts":[{"t":"實驗：把貓咪單獨留在家8小時，攝影機拍到的6個意外行為","h":"posts/post-001.html"},{"t":"貓咪呼噜聲的頻率實測：25-150 Hz 代表什麼意思？","h":"posts/post-002.html"},{"t":"多貓家庭階級關係：如何判斷誰是老大","h":"posts/post-018.html"},{"t":"貓咪分離焦慮：7個訊號與調整方案","h":"posts/post-019.html"}]},{"code":"140","name":"冷知識與新知","posts":[{"t":"貓咪一天躺 16 小時，其中 3 小時其實在裝睡","h":"posts/cat-ai-monitoring.html"},{"t":"室溫 28 度，貓的體感像 33 度：3 個降溫死角","h":"posts/cat-urban-heat.html"}]}]},{"code":"200","name":"狗訓練科學","icon":"🐕","page":"dog-training-science.html","groups":[{"code":"210","name":"日常行為矯正","posts":[{"t":"狗狗為什麼會撲人？5步驟修正方法","h":"posts/post-021.html"},{"t":"狗狗牽繩拉扯：5步驟鬆繩行走訓練","h":"posts/post-022.html"},{"t":"狗狗吠叫：6種類型與訓練方法","h":"posts/post-023.html"},{"t":"幼犬咬手咬腳：制止方法與常見錯誤","h":"posts/post-025.html"}]},{"code":"220","name":"訓練方法與工具","posts":[{"t":"響片 vs 口語標記：12隻狗的學習速度對比實驗","h":"posts/post-003.html"},{"t":"狗狗召回訓練：為什麼叫不回來","h":"posts/post-026.html"},{"t":"狗狗焦慮訓練：去敏感化與反向制約","h":"posts/post-027.html"},{"t":"響片訓練：Shaping方法訓練複雜行為","h":"posts/post-029.html"}]},{"code":"230","name":"行為解讀","posts":[{"t":"狗狗為什麼會翻肚子？行為學解析","h":"posts/post-024.html"},{"t":"狗狗為什麼會吃草？營養與本能解析","h":"posts/post-028.html"}]},{"code":"240","name":"冷知識與新知","posts":[{"t":"狗學會一個指令平均 15 次，但獎勵慢 2 秒就等於白練","h":"posts/dog-ai-training.html"},{"t":"狗的耳朵比人靈 4 倍：鞭炮季減敏要從 40 分貝開始","h":"posts/dog-city-noise.html"}]}]},{"code":"300","name":"寵物營養實驗室","icon":"🥼","page":"pet-nutrition-lab.html","groups":[{"code":"310","name":"營養原理與標示","posts":[{"t":"貓咪為什麼是專性肉食動物？營養學解析","h":"posts/post-030.html"},{"t":"狗狗可以吃素食嗎？營養學分析","h":"posts/post-031.html"},{"t":"寵物食品標籤怎麼看：成分表與保證值","h":"posts/post-032.html"}]},{"code":"320","name":"飲食管理主題","posts":[{"t":"貓咪不愛喝水怎麼辦：濕食比例、飲水點與流動水實測","h":"posts/post-033.html"},{"t":"寵物肥胖：為什麼超過50%的寵物過重","h":"posts/post-034.html"},{"t":"老貓老狗營養需求：熱量、蛋白質與水分的調整比例","h":"posts/post-037.html"},{"t":"貓狗換食指南：7天轉食法與挑食對策","h":"posts/post-038.html"}]},{"code":"330","name":"食材與成分安全","posts":[{"t":"市售10款貓糧成分實測：標榜無穀卻檢出穀物的品牌是？","h":"posts/post-004.html"},{"t":"生肉飲食BARF：好處、風險與科學證據","h":"posts/post-035.html"},{"t":"寵物食品防腐劑與添加劑：安全與風險","h":"posts/post-036.html"}]},{"code":"340","name":"冷知識與新知","posts":[{"t":"飼料成本 7 成在蛋白質：同重量價差可以到 3 倍","h":"posts/pet-food-cost.html"},{"t":"昆蟲蛋白 1 公斤只用牛肉 1/10 的水，但 8 成貓先聞就走","h":"posts/insect-protein-pets.html"}]}]},{"code":"400","name":"高齡寵物學","icon":"🧓","page":"senior-pet-studies.html","groups":[{"code":"410","name":"居家環境與行動","posts":[{"t":"老貓環境佈置：讓高齡貓咪安心生活的6個調整","h":"posts/post-039.html"},{"t":"老狗行動力照護：無障礙居家與溫和運動指南","h":"posts/post-040.html"},{"t":"高齡寵物感官變化：環境改造與生活適應","h":"posts/post-042.html"},{"t":"高齡寵物睡眠環境：規律作息與舒適休息空間","h":"posts/post-046.html"}]},{"code":"420","name":"飲食與日常觀察","posts":[{"t":"老貓飲食與飲水：高齡貓咪的餵食調整指南","h":"posts/post-041.html"},{"t":"老狗活動管理：高齡狗狗的運動與休息節奏","h":"posts/post-043.html"},{"t":"老貓食慾與體重觀察：高齡貓咪飲食變化指南","h":"posts/post-044.html"},{"t":"高齡毛孩生活品質觀察：日常照顧的溫柔調整","h":"posts/post-045.html"}]},{"code":"430","name":"陪伴與生命末期","posts":[{"t":"老狗行為變化觀察：每天5分鐘記錄陪伴高齡犬","h":"posts/post-005.html"},{"t":"陪伴高齡毛孩：最後階段的溫柔照護","h":"posts/post-047.html"}]},{"code":"440","name":"冷知識與新知","posts":[{"t":"老狗每天多睡 2 小時算正常，超過 4 小時要開始記錄","h":"posts/senior-pet-telecare.html"},{"t":"15 公分的門檻，對老狗等於人扛 10 公斤爬一層樓","h":"posts/senior-home-ramp.html"}]}]},{"code":"500","name":"幼犬幼貓成長誌","icon":"🌱","page":"puppy-kitten-growth.html","groups":[{"code":"510","name":"發育里程碑","posts":[{"t":"幼犬0-12週發育里程碑：每週的行為變化與關鍵任務","h":"posts/post-006.html"},{"t":"幼犬發育里程碑時間軸：從出生到12週的行為變化","h":"posts/post-050.html"},{"t":"幼貓發育里程碑：從出生到12週的行為與飲食變化","h":"posts/post-051.html"},{"t":"幼犬幼貓發育觀察：不同階段的發展重點","h":"posts/post-056.html"}]},{"code":"520","name":"社會化與情緒發展","posts":[{"t":"幼犬社會化關鍵期：3-14週發展指南","h":"posts/post-048.html"},{"t":"幼貓社會化與行為發育：2-7週定型期","h":"posts/post-049.html"},{"t":"幼犬恐懼期8-11週：如何避免創傷","h":"posts/post-054.html"},{"t":"幼貓分離焦慮預防：建立獨處能力","h":"posts/post-055.html"}]},{"code":"530","name":"飲食與遊戲發展","posts":[{"t":"幼犬斷奶與固體食物過渡：4-8週餵食","h":"posts/post-052.html"},{"t":"幼貓遊戲行為發展：狩獵練習與咬合力","h":"posts/post-053.html"}]},{"code":"540","name":"冷知識與新知","posts":[{"t":"幼犬社會化黃金期只有 16 週，前 5 週錯過就很難補","h":"posts/puppy-social-class.html"},{"t":"貓跳台每層差 30 公分，幼貓每天多動 40 分鐘","h":"posts/kitten-indoor-enrich.html"}]}]},{"code":"600","name":"異寵物種誌","icon":"🦎","page":"exotic-species-chronicles.html","groups":[{"code":"610","name":"爬蟲飼養","posts":[{"t":"豹紋守宮物種誌：沙漠晝行性的迷思與飼養參數的科學依據","h":"posts/post-007.html"},{"t":"鬃獅蜥飼養：UVB、溫度與食性","h":"posts/post-057.html"},{"t":"綠鬣蜥飼養誤區：為什麼多數活不過3年","h":"posts/post-060.html"},{"t":"陸龜溫度與光照需求：保溫燈與UVB","h":"posts/post-061.html"},{"t":"蛇類飼養環境配置：加熱墊與隱藏窩","h":"posts/post-063.html"}]},{"code":"620","name":"小型哺乳動物","posts":[{"t":"倉鼠品種比較：黃金鼠、三線鼠、老公公鼠","h":"posts/post-058.html"},{"t":"兔子的飲食結構：牧草、飼料與蔬菜的黃金比例","h":"posts/post-059.html"},{"t":"蜜袋鼯社會需求：為什麼不能單獨飼養","h":"posts/post-062.html"}]},{"code":"630","name":"鳥類與環境安全","posts":[{"t":"鳥類認知能力：鸚鵡語言與工具使用","h":"posts/post-064.html"},{"t":"異寵飼養環境安全檢查：避免致命錯誤的6個重點","h":"posts/post-065.html"}]},{"code":"640","name":"冷知識與新知","posts":[{"t":"停電 2 小時，爬蟲體溫掉 8 度：備援這樣算","h":"posts/reptile-heatwave-plan.html"},{"t":"異寵進口文件少 1 張，平均多等 21 天","h":"posts/exotic-import-rules.html"}]}]},{"code":"700","name":"寵物與城市","icon":"🏙️","page":"pets-and-city.html","groups":[{"code":"710","name":"交通與移動","posts":[{"t":"大眾運輸帶寵物規則：台鐵高鐵捷運公車","h":"posts/post-066.html"},{"t":"帶貓旅行準備清單：外出籠與旅館選擇","h":"posts/post-069.html"},{"t":"寵物計程車與接送服務：Uber Pet比較","h":"posts/post-073.html"}]},{"code":"720","name":"居住、法規與鄰里","posts":[{"t":"租屋族養寵：寵物友善租屋與簽約注意","h":"posts/post-067.html"},{"t":"城市遛狗法律責任：牽繩與排泄物規定","h":"posts/post-070.html"},{"t":"公寓養大型犬：噪音、空間與鄰居關係","h":"posts/post-072.html"}]},{"code":"730","name":"城市空間與消費","posts":[{"t":"寵物公園設計學：為什麼大多數狗公園其實對狗不友善","h":"posts/post-008.html"},{"t":"台北市寵物公園地圖與評比","h":"posts/post-068.html"},{"t":"寵物友善餐廳：全台連鎖與獨立餐廳比對","h":"posts/post-071.html"},{"t":"都市貓室內環境豐容：小公寓狩獵需求","h":"posts/post-074.html"}]},{"code":"740","name":"冷知識與新知","posts":[{"t":"租屋養寵被拒，6 成卡在押金而不是禁養","h":"posts/pet-rental-housing.html"},{"t":"捷運寵物只能待 1 節車廂，尖峰能上車的機率不到 3 成","h":"posts/pet-transit-rules.html"}]}]},{"code":"800","name":"寵物文化誌","icon":"📜","page":"pet-culture.html","groups":[{"code":"810","name":"歷史與信仰","posts":[{"t":"從神廟到沙發：貓咪如何用4000年征服人類家庭","h":"posts/post-009.html"},{"t":"日本貓文化：招財貓、貓站長與貓島","h":"posts/post-076.html"},{"t":"狗狗工作歷史：牧羊犬、搜救犬與導盲犬","h":"posts/post-077.html"}]},{"code":"820","name":"網路文化與消費","posts":[{"t":"貓咪如何成為網際網路統治者","h":"posts/post-075.html"},{"t":"為什麼現代人叫自己貓奴狗奴？","h":"posts/post-079.html"},{"t":"寵物時尚產業崛起：衣服與生日派對消費","h":"posts/post-080.html"}]},{"code":"830","name":"文學影視與生命議題","posts":[{"t":"寵物殯葬文化興起：火化與紀念花園","h":"posts/post-078.html"},{"t":"文學中的貓：從愛倫坡到村上春樹","h":"posts/post-081.html"},{"t":"電影中的狗狗：從忠犬小八到海底總動員","h":"posts/post-082.html"},{"t":"寵物心理學大眾迷思：專家說的和你以為的","h":"posts/post-083.html"}]},{"code":"840","name":"冷知識與新知","posts":[{"t":"台灣每 3 戶就有 1 戶養寵物，錢花在這 5 個地方","h":"posts/pet-economy-outlook.html"},{"t":"用 AI 重現毛孩聲音，8 成飼主 3 個月內就停用","h":"posts/pet-ai-memorial.html"}]}]},{"code":"900","name":"寵物商品科學","icon":"🛒","page":"pet-product-science.html","groups":[{"code":"910","name":"材質與結構","posts":[{"t":"寵物玩具材質安全：乳膠、橡膠與尼龍","h":"posts/post-086.html"},{"t":"貓抓板材質比較：瓦楞紙、劍麻與木頭","h":"posts/post-088.html"},{"t":"寵物窩墊支撐力測試：記憶棉與乳膠","h":"posts/post-089.html"},{"t":"寵物項圈與牽繩強度標準：尼龍與皮質","h":"posts/post-090.html"}]},{"code":"920","name":"成分與化學","posts":[{"t":"貓砂除臭機制：活性炭、沸石與酵素比較","h":"posts/post-084.html"},{"t":"寵物洗毛精成分解讀：SLS與防腐劑","h":"posts/post-085.html"},{"t":"寵物除臭噴霧成分：酵素與化學除臭劑","h":"posts/post-091.html"}]},{"code":"930","name":"電子產品與安全","posts":[{"t":"市售8款貓砂除臭力對比實驗：活性炭、沸石、酵素誰最有效？","h":"posts/post-010.html"},{"t":"寵物電子用品電磁輻射與安全性","h":"posts/post-087.html"},{"t":"智慧寵物用品資安風險：餵食器被駭案例","h":"posts/post-092.html"}]},{"code":"940","name":"冷知識與新知","posts":[{"t":"9 成智慧餵食器沒改預設密碼，10 分鐘就能被看光","h":"posts/smart-feeder-security.html"},{"t":"貓砂一年產生 60 公斤碳排，換 1 種材質少 4 成","h":"posts/cat-litter-carbon.html"}]}]},{"code":"1000","name":"順寵好物推薦","icon":"🛍️","page":"pet-goods-picks.html","groups":[{"code":"1010","name":"如廁與餵食設備","posts":[{"t":"貓砂盆推薦：開放式、封閉式與自動鏟屎機","h":"posts/post-093.html"},{"t":"寵物飲水機推薦：馬達噪音與濾芯成本比較","h":"posts/post-094.html"},{"t":"自動餵食器推薦：雙電源與App功能比較","h":"posts/post-095.html"},{"t":"貓糧推薦：成分、營養價值與適口性比較","h":"posts/post-101.html"}]},{"code":"1020","name":"休息與活動用品","posts":[{"t":"貓跳台推薦：穩定性、高度與材質比較","h":"posts/post-097.html"},{"t":"狗窩推薦：記憶棉與大型犬支撐力","h":"posts/post-098.html"}]},{"code":"1030","name":"外出、美容與紀錄","posts":[{"t":"「我家貓主子用過都說讚」——2026年最值得買的10樣寵物好物（不業配版）","h":"posts/post-011.html"},{"t":"寵物攝影機推薦：畫質、夜視與雙向語音","h":"posts/post-096.html"},{"t":"寵物美容工具推薦：指甲剪、梳子與電剪","h":"posts/post-099.html"},{"t":"寵物外出包推薦：透氣性與航空公司認證","h":"posts/post-100.html"}]},{"code":"1040","name":"冷知識與新知","posts":[{"t":"涼感墊只涼 40 分鐘，3 種降溫用品實測排名","h":"posts/pet-cooling-gear.html"},{"t":"出遊少帶 3 樣東西，毛孩不適風險多 2 倍","h":"posts/pet-travel-kit.html"}]}]}];

  /* ---------- 路徑推算（相容 https 與本機 file://） ---------- */
  var self = document.currentScript;
  if (!self) {
    var all = document.getElementsByTagName("script");
    for (var i = 0; i < all.length; i++) {
      if (all[i].src && all[i].src.indexOf("megamenu.js") > -1) { self = all[i]; break; }
    }
  }
  var ROOT = self ? self.src.replace(/js\/megamenu\.js.*$/, "") : "../";
  var current = (location.pathname.split("/").pop() || "index.html").toLowerCase();

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function count(cat) {
    var n = 0;
    cat.groups.forEach(function (g) { n += g.posts.length; });
    return n;
  }

  /* ============================================================
     1. Mega Panel
     ============================================================ */
  var mega = document.getElementById("phMega");
  if (mega) {
    var cards = DATA.map(function (cat) {
      var tags = cat.groups.slice(0, 3).map(function (g) {
        return "<span>" + esc(g.name) + "</span>";
      }).join("");
      return '<a class="ph-mega-card" href="' + ROOT + cat.page + '">' +
        '<span class="mc-ic">' + cat.icon + '</span>' +
        '<span class="mc-n">' + esc(cat.name) + '</span>' +
        '<span class="mc-d">' + cat.groups.length + ' 個主題群</span>' +
        '<span class="mc-g">' + tags + '</span>' +
        '</a>';
    }).join("");

    mega.innerHTML =
      '<div class="ph-panel-head"><h3>十大專欄<span>10 CATEGORIES</span></h3>' +
      '<a href="' + ROOT + 'blog.html">文章總覽 →</a></div>' +
      '<div class="ph-mega-grid">' + cards + '</div>' +
      '<div class="ph-mega-foot">' +
        '<a href="' + ROOT + 'blog.html">📚 全部文章</a>' +
        '<a href="' + ROOT + 'blog.html#all-posts">🗂️ 分類索引</a>' +
        '<a href="' + ROOT + 'rss.xml">📡 RSS 訂閱</a>' +
        '<a href="' + ROOT + 'index.html#about">🔬 編輯方法</a>' +
      '</div>';
  }

  /* ============================================================
     2. 分類 chips
     ============================================================ */
  var chips = document.getElementById("phChips");
  if (chips) {
    var html = '<a class="ph-chip" href="' + ROOT + 'blog.html">✨ 全部</a>';
    DATA.forEach(function (cat) {
      var on = current === String(cat.page).toLowerCase() ? " on" : "";
      html += '<a class="ph-chip' + on + '" href="' + ROOT + cat.page + '">' +
        cat.icon + " " + esc(cat.name) + "</a>";
    });
    chips.innerHTML = html;
  }

  /* ============================================================
     3. 熱門面板
     ============================================================ */
  var HOT = [
    { t: "把貓咪單獨留在家 8 小時：攝影機拍到的 6 個意外行為", h: "posts/post-001.html" },
    { t: "市售 10 款貓糧成分實測：標榜無穀卻檢出穀物", h: "posts/post-004.html" },
    { t: "市售 8 款貓砂除臭力對比：活性碳、沸石、酵素誰有效", h: "posts/post-010.html" },
    { t: "響片 vs 口語標記：12 隻狗的學習速度對比實驗", h: "posts/post-003.html" },
    { t: "貓咪呼嚕聲的頻率實測：25-150 Hz 代表什麼", h: "posts/post-002.html" },
    { t: "貓咪不愛喝水怎麼辦：濕食比例、飲水點與流動水實測", h: "posts/post-033.html" },
    { t: "寵物公園設計學：多數狗公園其實對狗不友善", h: "posts/post-008.html" },
    { t: "2026 最值得買的 10 樣寵物好物（不業配版）", h: "posts/post-011.html" },
    { t: "從神廟到沙發：貓咪如何用 4000 年征服人類家庭", h: "posts/post-009.html" },
    { t: "台灣每 3 戶就有 1 戶養寵物，錢花在這 5 個地方", h: "posts/pet-economy-outlook.html" }
  ];
  var hot = document.getElementById("phHot");
  if (hot) {
    hot.innerHTML =
      '<div class="ph-panel-head"><h3>熱門文章<span>TOP 10</span></h3>' +
      '<a href="' + ROOT + 'blog.html">文章總覽 →</a></div>' +
      '<div class="ph-hot-grid">' +
      HOT.map(function (it, i) {
        return '<a class="ph-hot-item" href="' + ROOT + it.h + '">' +
          '<span class="n">' + (i + 1) + '</span><span class="t">' + esc(it.t) + "</span></a>";
      }).join("") +
      "</div>";
  }

  /* ---------- 面板開關 ---------- */
  var panels = [
    { btn: document.getElementById("phMegaBtn"), panel: mega },
    { btn: document.getElementById("phHotBtn"), panel: hot }
  ].filter(function (p) { return p.btn && p.panel; });

  function closeAll(except) {
    panels.forEach(function (p) {
      if (p.panel === except) return;
      p.panel.classList.remove("is-open");
      p.panel.hidden = true;
      p.btn.setAttribute("aria-expanded", "false");
    });
  }
  function openPanel(p) {
    closeAll(p.panel);
    p.panel.hidden = false;
    p.panel.classList.add("is-open");
    p.btn.setAttribute("aria-expanded", "true");
  }
  function togglePanel(p) {
    if (p.panel.classList.contains("is-open")) {
      p.panel.classList.remove("is-open");
      p.btn.setAttribute("aria-expanded", "false");
      window.setTimeout(function () { if (!p.panel.classList.contains("is-open")) p.panel.hidden = true; }, 260);
    } else { openPanel(p); }
  }
  panels.forEach(function (p) {
    p.btn.addEventListener("click", function (e) {
      /* 導覽項目本身是連結（十大專欄／熱門文章）：點擊時開面板並照常跳轉 */
      if (p.btn.tagName === "A") {
        e.stopPropagation();
        if (!p.panel.classList.contains("is-open")) openPanel(p);
        return;
      }
      e.stopPropagation();
      togglePanel(p);
    });
    if (window.matchMedia("(hover:hover) and (min-width:901px)").matches) {
      p.btn.addEventListener("mouseenter", function () { openPanel(p); });
      p.panel.addEventListener("mouseleave", function () {
        p.panel.classList.remove("is-open");
        p.btn.setAttribute("aria-expanded", "false");
        window.setTimeout(function () { if (!p.panel.classList.contains("is-open")) p.panel.hidden = true; }, 260);
      });
    }
  });
  document.addEventListener("click", function (e) {
    if (!panels.length) return;
    var inBar = e.target.closest(".ph-header");
    if (!inBar) closeAll(null);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeAll(null);
  });

  /* ============================================================
     4. 分類目錄 Drawer
     ============================================================ */
  var toggle = el("button", "pl-nav-toggle", '<span class="pl-ico">☰</span><span>分類目錄</span>');
  toggle.type = "button";
  toggle.setAttribute("aria-controls", "plNav");
  toggle.setAttribute("aria-expanded", "false");

  var overlay = el("div", "pl-nav-overlay");
  var nav = el("nav", "pl-nav");
  nav.id = "plNav";
  nav.setAttribute("aria-label", "文章分類目錄");

  nav.appendChild(el("div", "pl-nav-head",
    '<h2>📚 文章分類目錄</h2>' +
    '<p>十大專欄 · 依主題逐篇展開</p>' +
    '<button class="pl-nav-close" type="button" aria-label="關閉分類目錄">✕</button>'));

  var searchWrap = el("div", "pl-nav-search");
  var input = document.createElement("input");
  input.type = "search";
  input.placeholder = "搜尋文章標題或主題…";
  input.setAttribute("aria-label", "搜尋文章");
  searchWrap.appendChild(input);
  nav.appendChild(searchWrap);

  var body = el("div", "pl-nav-body");
  nav.appendChild(body);

  var foot = el("div", "pl-nav-foot",
    '<a href="' + ROOT + 'blog.html">全部文章</a>' +
    '<a href="' + ROOT + 'sitemap.xml">網站地圖</a>' +
    '<a href="' + ROOT + 'rss.xml">RSS</a>' +
    '<a href="' + ROOT + 'index.html">回首頁</a>');
  nav.appendChild(foot);

  var openState = {};
  try { openState = JSON.parse(sessionStorage.getItem("plNavOpen") || "{}") || {}; } catch (e) { openState = {}; }

  DATA.forEach(function (cat) {
    var grp = el("div", "pl-grp");
    if (openState[cat.code]) grp.classList.add("open");

    var btn = el("button", "pl-grp-btn",
      '<span class="pl-icon">' + cat.icon + '</span>' +
      '<span class="pl-name">' + esc(cat.name) + '</span>' +
      '<span class="pl-caret">▶</span>');
    btn.type = "button";
    btn.setAttribute("aria-expanded", openState[cat.code] ? "true" : "false");

    var sub = el("div", "pl-sub");
    if (String(cat.page).toLowerCase() === current) btn.classList.add("is-current");

    var cl = el("a", "pl-cat-link", "前往分類首頁 →");
    cl.href = ROOT + cat.page;
    sub.appendChild(cl);

    cat.groups.forEach(function (g) {
      var sg = el("div", "pl-sub-grp");
      sg.appendChild(el("div", "pl-sub-title", esc(g.name)));
      var ul = el("ul", "pl-links");
      g.posts.forEach(function (p) {
        var li = document.createElement("li");
        var a = el("a", null, esc(p.t));
        a.href = ROOT + p.h;
        if (p.h.split("/").pop().toLowerCase() === current) a.classList.add("pl-current");
        li.appendChild(a);
        ul.appendChild(li);
      });
      sg.appendChild(ul);
      sub.appendChild(sg);
    });

    btn.addEventListener("click", function () {
      var open = grp.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      openState[cat.code] = open;
      try { sessionStorage.setItem("plNavOpen", JSON.stringify(openState)); } catch (e) {}
    });

    grp.appendChild(btn);
    grp.appendChild(sub);
    body.appendChild(grp);
  });

  /* ---------- 搜尋 ---------- */
  input.addEventListener("input", function () {
    var q = input.value.trim().toLowerCase();
    var any = false;
    Array.prototype.forEach.call(body.querySelectorAll(".pl-grp"), function (grp) {
      var grpHit = false;
      Array.prototype.forEach.call(grp.querySelectorAll(".pl-links li"), function (li) {
        var hit = !q || li.textContent.toLowerCase().indexOf(q) > -1;
        li.style.display = hit ? "" : "none";
        if (hit) grpHit = true;
      });
      Array.prototype.forEach.call(grp.querySelectorAll(".pl-sub-grp"), function (sg) {
        var visible = sg.querySelectorAll('.pl-links li:not([style*="display: none"])').length;
        sg.style.display = visible ? "" : "none";
      });
      grp.style.display = grpHit || !q ? "" : "none";
      if (q && grpHit) grp.classList.add("open");
      if (grpHit) any = true;
    });
    var empty = document.getElementById("plNavEmpty");
    if (!any && q) {
      if (!empty) {
        empty = el("div", "pl-empty", "找不到符合的文章，換個關鍵字試試。");
        empty.id = "plNavEmpty";
        body.appendChild(empty);
      }
    } else if (empty) { empty.remove(); }
  });

  /* ---------- 開關 ---------- */
  function openNav() {
    document.body.classList.add("pl-nav-open");
    document.body.style.overflow = "hidden";
    toggle.setAttribute("aria-expanded", "true");
    closeAll(null);
    if (nav.querySelector(".pl-current")) {
      var cur = nav.querySelector(".pl-current");
      var grp = cur.closest(".pl-grp");
      if (grp && !grp.classList.contains("open")) {
        grp.classList.add("open");
        grp.querySelector(".pl-grp-btn").setAttribute("aria-expanded", "true");
      }
      setTimeout(function () { cur.scrollIntoView({ block: "center" }); }, 320);
    }
  }
  function closeNav() {
    document.body.classList.remove("pl-nav-open");
    document.body.style.overflow = "";
    toggle.setAttribute("aria-expanded", "false");
  }
  toggle.addEventListener("click", openNav);
  overlay.addEventListener("click", closeNav);
  nav.querySelector(".pl-nav-close").addEventListener("click", closeNav);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && document.body.classList.contains("pl-nav-open")) closeNav();
  });

  var burger = document.getElementById("phBurger");
  if (burger) burger.addEventListener("click", openNav);

  document.body.appendChild(toggle);
  document.body.appendChild(overlay);
  document.body.appendChild(nav);

  /* 深層連結：#plnav 或 ?plnav=1 直接展開目錄 */
  if (location.hash === "#plnav" || /[?&]plnav=1/.test(location.search)) openNav();
})();
