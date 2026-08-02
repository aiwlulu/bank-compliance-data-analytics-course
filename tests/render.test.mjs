import assert from "node:assert/strict";
import test from "node:test";

import { renderUnit, setConfig } from "../src/web/js/render.js";

test("renderUnit shows decision, AI boundary, and official sources", () => {
  setConfig({
    kinds: [],
    grades: [],
    ui: { unitTypes: { "case-study": "作品集實作" }, assessmentLabel: "完成實作" },
  });

  const html = renderUnit(
    {
      id: "case",
      name: "AML 案例",
      type: "case-study",
      decision: "先定義風險，再設定參數。",
      ai_boundary: "AI 不作最終個案判斷。",
      assessment: "完成一份可覆核分析。",
      sources: [
        {
          title: "金融機構防制洗錢辦法",
          url: "https://law.fsc.gov.tw/LawContent.aspx?id=GL002155",
          checked: "2026-08-02",
        },
      ],
      drills: [],
    },
    false,
  );

  assert.match(html, /判斷重點/);
  assert.match(html, /先定義風險/);
  assert.match(html, /AI 使用邊界/);
  assert.match(html, /AI 不作最終個案判斷/);
  assert.match(html, /金融機構防制洗錢辦法/);
  assert.match(html, /2026-08-02/);
  assert.doesNotMatch(html, /尚未找到合格影片/);
  assert.match(html, /<div class="Unit__header">/);
  assert.match(html, /aria-label="標記 AML 案例為完成"/);
  assert.match(html, /aria-expanded="false"/);
  assert.doesNotMatch(html, /<button class="Unit__header"/);
});
