function doGet() {
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('AI Prompt Rater & Optimizer')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

function evaluateAndSavePrompt(userName, userPrompt) {
  const apiKey = PropertiesService.getScriptProperties().getProperty('GEMINI_API_KEY');
  const url = `https://generativelanguage.googleapis.com/v1beta/models/gemini-4-hydrogen:generateContent?key=${apiKey}`;

  const systemInstruction = `
You are an expert Prompt Engineering Evaluator. Evaluate the user's prompt on a scale of 1 to 10 (1 = Bad, 10 = Excellent).
Dynamically adjust your expectations based on the complexity of the user's request—simple tasks do not need every heavy constraint, while complex tasks require thorough structure.

Evaluate against these 11 components where applicable:
1. Objective / Goal
2. Context
3. Persona
4. Open Ended with Boundaries - Timeframe
5. Rules that LLM needs to follow
6. Unbiased
7. Structure of Prompt Output
8. Clarifying questions
9. Incentive/Reward
10. Negative Consequence
11. Assumption Handling

Return ONLY a valid JSON object matching this exact structure:
{
  "score": 8,
  "complexity_level": "Moderate",
  "feedback": "Bullet points explaining what was done well and which of the 11 components are missing or need improvement.",
  "improved_prompt": "A complete, rewritten 10/10 version of their prompt incorporating the missing components appropriately."
}`;

  const payload = {
    systemInstruction: { parts: [{ text: systemInstruction }] },
    contents: [{ parts: [{ text: `User Prompt to evaluate:\n\n${userPrompt}` }] }],
    generationConfig: {
      responseMimeType: "application/json"
    }
  };

  const options = {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  };

  const response = UrlFetchApp.fetch(url, options);
  const jsonResponse = JSON.parse(response.getContentText());
  const resultText = jsonResponse.candidates[0].content.parts[0].text;
  const evaluation = JSON.parse(resultText);

  // Save directly to the Google Sheet
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  sheet.appendRow([
    new Date(),
    userName,
    userPrompt,
    evaluation.score,
    evaluation.feedback,
    evaluation.improved_prompt
  ]);

  return evaluation;
}