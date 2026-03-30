from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont('STHeiti', '/System/Library/Fonts/STHeiti Medium.ttc', subfontIndex=0))

FONT    = 'STHeiti'
BLACK   = colors.HexColor('#1a1a1a')
DARK    = colors.HexColor('#222222')
GRAY    = colors.HexColor('#888888')
CODE_BG = colors.HexColor('#2b2b2b')
WHITE   = colors.white

def ps(size=10, color=BLACK, indent=0, align=0):
    return ParagraphStyle('s', fontName=FONT, fontSize=size,
                          leading=size*1.7, textColor=color,
                          leftIndent=indent, alignment=align)

def chapter_header(roman, title):
    elems = [Paragraph(f'Chapter {roman}', ps(18)),
             Paragraph(title, ps(16)),
             HRFlowable(width='100%', thickness=1, color=BLACK),
             Spacer(1, 4*mm)]
    return elems

def code_block(text):
    t = Table([[text]], colWidths=[160*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0),(-1,-1), CODE_BG),
        ('FONTNAME',      (0,0),(-1,-1), FONT),
        ('FONTSIZE',      (0,0),(-1,-1), 9),
        ('TEXTCOLOR',     (0,0),(-1,-1), WHITE),
        ('TOPPADDING',    (0,0),(-1,-1), 8),
        ('BOTTOMPADDING', (0,0),(-1,-1), 8),
        ('LEFTPADDING',   (0,0),(-1,-1), 10),
    ]))
    return t

def make_cover(module_id, subtitle):
    elems = [Spacer(1, 80*mm),
             Paragraph('Piscine 101', ps(36, align=1)),
             Spacer(1, 6*mm),
             Paragraph(f'Python AI {module_id:02d}', ps(36, align=1)),
             Spacer(1, 100*mm)]
    elems.append(Table(
        [['Summary:', f'このドキュメントは、Piscine 101 の PYTHON AI {module_id:02d}\nモジュール用の課題である。']],
        colWidths=[25*mm, 120*mm],
        style=TableStyle([
            ('FONTNAME',  (0,0),(-1,-1), FONT),
            ('FONTSIZE',  (0,0),(-1,-1), 8),
            ('TEXTCOLOR', (0,0),(0,0),   GRAY),
            ('VALIGN',    (0,0),(-1,-1), 'TOP'),
        ])
    ))
    elems.append(PageBreak())
    return elems

def make_toc(exercises):
    romans_ex = ['III','IV','V','VI','VII','VIII']
    elems = [Paragraph('Contents', ps(22)),
             HRFlowable(width='100%', thickness=1, color=BLACK),
             Spacer(1, 4*mm)]
    chapters = [('I','Instructions',2), ('II','Foreword',3)]
    for i,(num,title) in enumerate(exercises):
        chapters.append((romans_ex[i], f'Exercise {num} : {title}', 4+i*2))
    for roman, title, pg in chapters:
        row = [[Paragraph(roman, ps(11)), Paragraph(title, ps(11)), Paragraph(str(pg), ps(11, align=2))]]
        t = Table(row, colWidths=[15*mm, 130*mm, 25*mm])
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
        elems.append(t)
    elems.append(PageBreak())
    return elems

def make_instructions(libs):
    elems = []
    elems += chapter_header('I', 'Instructions')
    for item in [
        '課題に関する噂に惑わされないよう気をつけ、信用しないこと。',
        'この書類は、提出前に変更になる可能性があるため、気をつけること。',
        'ファイルとディレクトリへの権限があることを、あらかじめ確認すること。',
        'すべての課題は、提出手順に従い行うこと。',
        '課題の確認と評価は、あなたの周りにいる受験者により行われる。',
        '課題は、簡単なものから徐々に難しくなるように並べられている。',
        '課題で指定されていないものは、どんなファイルもディレクトリ内に置かないこと。',
        '各問題で Python のバージョン指定がない場合は python3.11 以上を使用すること。',
        'グローバルスコープに変数やコードを記載しないこと（import を除く）。',
        'プログラムの例外処理を行うこと。',
        '各問題に取り組む際は Virtualenv を使用すること。',
        'APIキーは環境変数または .env ファイルで管理し、コードに直接記載しないこと。',
    ]:
        elems.append(Paragraph(f'• {item}', ps(10, indent=10)))
    elems.append(Spacer(1, 4*mm))
    elems.append(code_block(f'python3 -m venv myenv\nsource myenv/bin/activate\npip install {libs}'))
    elems.append(Spacer(1, 4*mm))
    elems.append(Paragraph('提出ファイルの中に、以下のようなコードを必ず記載すること。', ps(10)))
    elems.append(Spacer(1, 2*mm))
    elems.append(code_block("if __name__ == '__main__':\n    your_function( whatever, parameter, is, required )"))
    elems.append(PageBreak())
    return elems

def make_foreword(text, flow_items):
    elems = []
    elems += chapter_header('II', 'Foreword')
    elems.append(Paragraph(text, ps(10)))
    elems.append(Spacer(1, 4*mm))
    elems.append(Paragraph('学習の流れ：', ps(10)))
    for item in flow_items:
        elems.append(Paragraph(f'• {item}', ps(10, indent=10)))
    elems.append(PageBreak())
    return elems

def make_ex(roman, ex_num, title, dir_name, file_name, libraries,
            description, requirements, example_input, example_output, main_call):
    elems = []
    elems += chapter_header(roman, f'Exercise {ex_num} : {title}')
    hdr = Table([[f'Exercise {ex_num}'], [title]], colWidths=[160*mm])
    hdr.setStyle(TableStyle([
        ('BACKGROUND',    (0,0),(-1,-1), DARK),
        ('TEXTCOLOR',     (0,0),(-1,-1), WHITE),
        ('FONTNAME',      (0,0),(-1,-1), FONT),
        ('FONTSIZE',      (0,0),(-1,-1), 11),
        ('ALIGN',         (0,0),(-1,-1), 'CENTER'),
        ('TOPPADDING',    (0,0),(-1,-1), 6),
        ('BOTTOMPADDING', (0,0),(-1,-1), 6),
    ]))
    elems.append(hdr)
    info = Table(
        [['提出するディレクトリ', f': {dir_name}'],
         ['提出するファイル',     f': {file_name}'],
         ['使用可能なライブラリ', f': {libraries}']],
        colWidths=[50*mm, 110*mm])
    info.setStyle(TableStyle([
        ('FONTNAME',        (0,0),(-1,-1), FONT),
        ('FONTSIZE',        (0,0),(-1,-1), 10),
        ('TOPPADDING',      (0,0),(-1,-1), 5),
        ('BOTTOMPADDING',   (0,0),(-1,-1), 5),
        ('LEFTPADDING',     (0,0),(0,-1),  4),
        ('BOX',             (0,0),(-1,-1), 0.5, colors.HexColor('#cccccc')),
        ('INNERGRID',       (0,0),(-1,-1), 0.5, colors.HexColor('#cccccc')),
    ]))
    elems.append(info)
    elems.append(Spacer(1, 4*mm))
    elems.append(Paragraph(description, ps(10)))
    elems.append(Spacer(1, 3*mm))
    for req in requirements:
        if req.startswith('-'):
            elems.append(Paragraph(f'  {req}', ps(10, indent=10)))
        else:
            elems.append(Paragraph(f'• {req}', ps(10, indent=10)))
    elems.append(Spacer(1, 3*mm))
    elems.append(Paragraph('例）', ps(10)))
    elems.append(code_block(f'?>{example_input}\n{example_output}\n?>'))
    elems.append(Spacer(1, 3*mm))
    elems.append(Paragraph('• 定義した関数を以下のように呼び出すこと。', ps(10, indent=10)))
    elems.append(code_block(main_call))
    elems.append(PageBreak())
    return elems

def make_bonus(items):
    elems = []
    elems += chapter_header('IX', 'Bonus part')
    for item in items:
        elems.append(Paragraph(f'• {item}', ps(10, indent=10)))
    return elems

def build_pdf(path, story):
    doc = SimpleDocTemplate(path, pagesize=A4,
                            leftMargin=25*mm, rightMargin=25*mm,
                            topMargin=20*mm, bottomMargin=20*mm)
    doc.build(story)
    print(f'Generated: {path}')


# ============================================================
# Module 03 — 会話設計とプロンプトエンジニアリング
# ============================================================
exercises_03 = [
    ('00', 'システムプロンプトの設計'),
    ('01', 'マルチターン会話の実装'),
    ('02', 'Few-shotプロンプティング'),
    ('03', 'チェーン・オブ・ソート'),
    ('04', 'プロンプトテンプレートの作成'),
    ('05', '会話ペルソナの構築'),
]

story03 = []
story03 += make_cover(3, '会話設計とプロンプトエンジニアリング')
story03 += make_toc(exercises_03)
story03 += make_instructions('anthropic python-dotenv')
story03 += make_foreword(
    'プロンプトエンジニアリングは、Claude API から望む出力を引き出すための技術である。'
    'このモジュールでは、システムプロンプトの設計からマルチターン会話の管理、'
    'Few-shot 学習やチェーン・オブ・ソートまで、高品質な応答を得るための手法を体系的に習得する。',
    ['システムプロンプトによるAIの役割設定',
     '会話履歴を保持したマルチターン会話の実装',
     'Few-shot プロンプティングによる出力品質の向上',
     'チェーン・オブ・ソートによる段階的推論',
     '再利用可能なプロンプトテンプレートの設計']
)

story03 += make_ex('III','00','システムプロンプトの設計','ex00/','system_prompt.py','anthropic',
    'システムプロンプトは Claude の役割・口調・制約を定義する最も基本的な手法である。'
    '用途に応じた効果的なシステムプロンプトを設計せよ。',
    ['system_prompt(role, user_message) 関数が定義されている system_prompt.py を作成せよ。',
     'system パラメータに役割定義を設定し、同じ質問に対する応答の変化を確認すること。',
     '以下の3つのロールで「今日の天気はどうですか？」を送信すること。',
     '- 「あなたは気象予報士です。専門的な言葉で答えてください。」',
     '- 「あなたは小学生に話しかける先生です。やさしい言葉で答えてください。」',
     '- 「あなたは詩人です。詩的な表現で答えてください。」',
     '各ロールと応答を出力し、システムプロンプトによる違いを確認すること。'],
    'python3 system_prompt.py',
    '[気象予報士]\n本日は高気圧に覆われており、晴天が続く見込みです...\n[先生]\nきょうはおひさまがいっぱいで、とってもいいおてんきですよ！\n[詩人]\n空は青きキャンバス、雲は白き絵筆...',
    "if __name__ == '__main__':\n    system_prompt('気象予報士', '今日の天気はどうですか？')")

story03 += make_ex('IV','01','マルチターン会話の実装','ex01/','multi_turn.py','anthropic',
    '会話履歴を messages リストに積み重ねることで、文脈を保持したマルチターン会話が実現できる。'
    '自然な対話を継続できるシステムを実装せよ。',
    ['multi_turn() 関数が定義されている multi_turn.py を作成せよ。',
     'messages リストに会話履歴を蓄積し、文脈を保持すること。',
     'ユーザー入力を受け取り、Claudeと対話するループを実装すること。',
     '"quit" または "exit" と入力したら対話を終了すること。',
     '各ターンで messages に {"role": "user", ...} と {"role": "assistant", ...} を追加すること。',
     '会話終了時に総ターン数を出力すること。'],
    'python3 multi_turn.py',
    'あなた: 自己紹介してください。\nClaude: はじめまして！私はClaude、Anthropic...\nあなた: 好きな食べ物はありますか？\nClaude: 先ほどの自己紹介の通り、私はAIですので...\nあなた: quit\n会話終了。総ターン数: 2',
    "if __name__ == '__main__':\n    multi_turn()")

story03 += make_ex('V','02','Few-shotプロンプティング','ex02/','few_shot.py','anthropic',
    'Few-shot プロンプティングでは、具体的な例示をプロンプトに含めることで、'
    'Claude の出力形式や品質を精密にコントロールできる。',
    ['few_shot(examples, query) 関数が定義されている few_shot.py を作成せよ。',
     'examples は (入力, 期待する出力) のタプルのリストとして渡すこと。',
     'プロンプト内に例示を組み込み、同じ形式で query に答えさせること。',
     '以下の3パターンで実験すること。',
     '- 例示0件（Zero-shot）',
     '- 例示1件（One-shot）',
     '- 例示3件（Few-shot）',
     '各パターンの出力を比較し、例示数による品質変化を確認すること。'],
    'python3 few_shot.py',
    '[Zero-shot] 感情: ポジティブ\n[One-shot]  感情: ポジティブ\n[Few-shot]  感情: ポジティブ（確信度: 高）\n品質向上: Few-shot が最も一貫した形式で出力された。',
    "if __name__ == '__main__':\n    examples = [('最高の映画だった！', 'ポジティブ')]\n    few_shot(examples, 'とても良い体験でした。')")

story03 += make_ex('VI','03','チェーン・オブ・ソート','ex03/','chain_of_thought.py','anthropic',
    'チェーン・オブ・ソート（CoT）は、複雑な問題を段階的に推論させる手法である。'
    '「ステップごとに考えてください」と指示するだけで精度が大きく向上する。',
    ['chain_of_thought(problem) 関数が定義されている chain_of_thought.py を作成せよ。',
     '通常のプロンプトと CoT プロンプトの両方で同じ問題を解かせること。',
     'CoT プロンプトには「ステップごとに考えて答えてください」と明示すること。',
     '以下の2問で比較すること。',
     '- 数学: 「りんごが15個あります。3人に同じ数ずつ配ると1人何個？」',
     '- 論理: 「AはBより速い。BはCより速い。3人で一番遅いのは誰？」',
     '通常応答と CoT 応答を並べて出力し、推論過程の違いを確認すること。'],
    'python3 chain_of_thought.py',
    '[通常] 5個\n[CoT]\nステップ1: りんごは15個\nステップ2: 3人で分ける → 15 / 3 = 5\n答え: 5個\nCoT の方が推論過程が明確で検証しやすい。',
    "if __name__ == '__main__':\n    chain_of_thought('りんごが15個あります。3人に同じ数ずつ配ると1人何個？')")

story03 += make_ex('VII','04','プロンプトテンプレートの作成','ex04/','prompt_template.py','anthropic',
    '再利用可能なプロンプトテンプレートを設計することで、一貫した品質の応答を効率的に生成できる。'
    'テンプレートクラスを実装せよ。',
    ['PromptTemplate クラスが定義されている prompt_template.py を作成せよ。',
     'テンプレートは {変数名} 形式のプレースホルダーを持つこと。',
     'format(**kwargs) メソッドでプレースホルダーを置換すること。',
     '以下の3種類のテンプレートを実装し、それぞれ Claude に送信すること。',
     '- 翻訳テンプレート: {text} を {language} に翻訳してください。',
     '- 要約テンプレート: 以下のテキストを{length}文字以内で要約してください: {text}',
     '- コードレビューテンプレート: 以下の{language}コードをレビューしてください: {code}',
     '各テンプレートの使用例と出力を表示すること。'],
    'python3 prompt_template.py',
    '[翻訳] Hello, World! → こんにちは、世界！\n[要約] 入力: 200字のテキスト → 要約: 50字以内に圧縮\n[コードレビュー] 改善点を3つ指摘',
    "if __name__ == '__main__':\n    t = PromptTemplate('{text} を {language} に翻訳してください。')\n    print(t.format(text='Hello', language='日本語'))")

story03 += make_ex('VIII','05','会話ペルソナの構築','ex05/','persona.py','anthropic',
    '一貫したキャラクター設定を持つ AI アシスタントを構築せよ。'
    'ペルソナを定義し、どんな質問にも設定を崩さず応答するシステムを実装する。',
    ['Persona クラスが定義されている persona.py を作成せよ。',
     'コンストラクタで名前・性格・口調・制約を受け取ること。',
     'chat(user_message) メソッドで会話履歴を保持しながら応答すること。',
     '以下のペルソナを実装し、各3回以上の会話をテストすること。',
     '- 「博士」: 科学的で論理的、専門用語を使う、語尾は「〜である」',
     '- 「ゆるキャラ」: フレンドリー、絵文字を多用、語尾は「〜だよ！」',
     '異なるペルソナ間でシステムプロンプトの違いを出力すること。'],
    'python3 persona.py',
    '[博士] おはようございます → 本日の挨拶を承った。今日も知識の探求に励もうではないか。\n[ゆるキャラ] おはようございます → おはよー！今日もいい日になりそうだよ！',
    "if __name__ == '__main__':\n    hakase = Persona('博士', '科学的で論理的', '〜である')\n    hakase.chat('おはようございます')")

story03 += make_bonus([
    '感情分析を組み込んだ動的なシステムプロンプト切り替えの実装。',
    'プロンプトの品質を自動評価するスコアリングシステムの作成。',
    '複数言語対応のテンプレートエンジンの構築。',
    'ペルソナの記憶機能（長期記憶）の実装。',
])

build_pdf('/Users/kawada/Desktop/42tokyo/Python_AI_03.pdf', story03)


# ============================================================
# Module 04 — ツール呼び出しとエージェント開発
# ============================================================
exercises_04 = [
    ('00', 'ツール定義の基礎'),
    ('01', '単一ツールの実装'),
    ('02', 'ツール実行結果の処理'),
    ('03', '複数ツールの連携'),
    ('04', 'エージェントループの実装'),
    ('05', 'カスタムエージェントの構築'),
]

story04 = []
story04 += make_cover(4, 'ツール呼び出しとエージェント開発')
story04 += make_toc(exercises_04)
story04 += make_instructions('anthropic python-dotenv')
story04 += make_foreword(
    'Claude API の Tool use 機能を使うと、Claude が自律的に外部ツールを呼び出して'
    'タスクを解決できる。このモジュールでは JSON スキーマによるツール定義から始め、'
    '複数ツールの連携、エージェントループの実装まで段階的に習得する。',
    ['JSON スキーマによるツール定義',
     'Claude からのツール呼び出しリクエストの処理',
     'ツール実行結果を Claude に返す flow の実装',
     '複数ツールを自律的に選択するエージェントの構築',
     '目標達成まで繰り返すエージェントループの設計']
)

story04 += make_ex('III','00','ツール定義の基礎','ex00/','tool_basic.py','anthropic',
    'Tool use では JSON スキーマでツールの名前・説明・パラメータを定義する。'
    'Claude はこの定義を元に適切なツールを選択して呼び出す。',
    ['tool_basic() 関数が定義されている tool_basic.py を作成せよ。',
     '以下の2つのツールを JSON スキーマで定義すること。',
     '- get_weather(city: str): 都市の天気を返す（モック関数でよい）',
     '- calculate(expression: str): 数式を評価して結果を返す',
     'tools パラメータに定義したツールリストを渡して Claude に送信すること。',
     'Claude がどのツールを呼び出したかを出力すること。',
     '実際にツール関数を実行し、結果を表示すること。'],
    'python3 tool_basic.py',
    'ユーザー: 東京の天気は？\nClaude → ツール呼び出し: get_weather(city="東京")\nツール実行結果: 晴れ、気温22度\nClaude: 東京は現在晴れで気温22度です。',
    "if __name__ == '__main__':\n    tool_basic()")

story04 += make_ex('IV','01','単一ツールの実装','ex01/','single_tool.py','anthropic',
    '計算ツールを実装し、Claude が数学的な問題を解く際に自動的に呼び出すシステムを構築せよ。',
    ['single_tool(question) 関数が定義されている single_tool.py を作成せよ。',
     'eval() を使った計算ツール calculator(expression) を実装すること。',
     '（安全のため、数字と演算子のみ許可するバリデーションを追加すること）',
     'Claude に数学の問題を投げ、ツールを使って正確に計算させること。',
     'ツール呼び出しの入力と出力をログ形式で出力すること。',
     '以下の3問で動作確認すること。',
     '- 「1234 x 5678 の答えは？」',
     '- 「円の面積（半径=7）を計算してください」',
     '- 「2の10乗はいくつですか？」'],
    'python3 single_tool.py',
    '[ツール入力] expression: "1234 * 5678"\n[ツール出力] 7006652\nClaude: 1234 x 5678 の答えは 7,006,652 です。',
    "if __name__ == '__main__':\n    single_tool('1234 x 5678 の答えは？')")

story04 += make_ex('V','02','ツール実行結果の処理','ex02/','tool_result.py','anthropic',
    'ツールの実行結果を適切に Claude に返すことで、Claude は結果を元に最終的な回答を生成できる。'
    'このループ処理を正確に実装せよ。',
    ['tool_result(user_message) 関数が定義されている tool_result.py を作成せよ。',
     '以下のツールを実装すること。',
     '- get_stock_price(symbol: str): 株価を返す（モック: AAPL=180, GOOGL=140, MSFT=380）',
     '- convert_currency(amount: float, from_currency: str, to_currency: str): 通貨変換',
     'ツール呼び出し後、tool_use_id を含む tool_result ブロックを messages に追加すること。',
     'Claude が最終回答を生成するまで処理を継続すること。',
     '処理の各ステップ（呼び出し・実行・最終応答）をログ出力すること。'],
    'python3 tool_result.py',
    'Step 1: Claude → get_stock_price(symbol="AAPL")\nStep 2: ツール実行 → $180\nStep 3: convert_currency(180, "USD", "JPY")\nStep 4: ツール実行 → 27,000円\nStep 5: Claude → AAPLの株価は約27,000円です。',
    "if __name__ == '__main__':\n    tool_result('AAPLの株価を円で教えてください')")

story04 += make_ex('VI','03','複数ツールの連携','ex03/','multi_tools.py','anthropic',
    '複数のツールを組み合わせることで、複雑なタスクを段階的に解決できる。'
    'Claude が自律的にツールを選択して連携させるシステムを構築せよ。',
    ['multi_tools(task) 関数が定義されている multi_tools.py を作成せよ。',
     '以下の4つのツールを実装すること。',
     '- search_web(query: str): Web検索（モック: 検索結果テキストを返す）',
     '- get_current_time(): 現在時刻を返す',
     '- save_note(title: str, content: str): メモを保存（辞書に格納）',
     '- get_saved_notes(): 保存済みメモの一覧を返す',
     'Claude が必要なツールを自律的に選択し、タスクを完了させること。',
     '各ツール呼び出しのシーケンスを番号付きで出力すること。'],
    'python3 multi_tools.py',
    'タスク: 今日の日付とPythonの最新情報を調べてメモして\n[1] get_current_time() → 2025-01-15\n[2] search_web("Python latest news") → Python 3.13...\n[3] save_note("Python情報", "2025-01-15: ...") → 保存完了\nClaude: メモに保存しました。',
    "if __name__ == '__main__':\n    multi_tools('今日の日付とPythonの最新情報を調べてメモして')")

story04 += make_ex('VII','04','エージェントループの実装','ex04/','agent_loop.py','anthropic',
    'エージェントループは、Claude がタスク完了まで自律的にツールを選択・実行し続ける仕組みである。'
    '停止条件を設けた安全なループを実装せよ。',
    ['agent_loop(goal) 関数が定義されている agent_loop.py を作成せよ。',
     'Claude が stop_reason == "tool_use" の間、ツールを実行し続けるループを実装すること。',
     'stop_reason == "end_turn" になったら最終回答を出力してループを終了すること。',
     '無限ループ防止のため最大10回の制限を設けること。',
     '以下のツールを用意すること。',
     '- list_files(): ファイル一覧を返す（モックデータ）',
     '- read_file(name: str): ファイル内容を返す（モックデータ）',
     '- write_file(name: str, content: str): ファイルを書き込む',
     'ループの各反復でステップ番号と実行したツールを出力すること。'],
    'python3 agent_loop.py',
    'ゴール: ファイル一覧を確認して report.txt を作成して\n[Step 1] list_files() → ["data.csv", "config.json"]\n[Step 2] write_file("report.txt", "ファイル数: 2...") → 完了\n[完了] report.txt を作成しました。',
    "if __name__ == '__main__':\n    agent_loop('ファイル一覧を確認してreport.txtを作成して')")

story04 += make_ex('VIII','05','カスタムエージェントの構築','ex05/','custom_agent.py','anthropic',
    'これまでの知識を統合し、特定の目的に特化したカスタムエージェントを設計・実装せよ。',
    ['Agent クラスが定義されている custom_agent.py を作成せよ。',
     'コンストラクタで目的（purpose）・使用可能なツールリスト・最大ステップ数を受け取ること。',
     'run(task) メソッドでエージェントループを実行すること。',
     'get_history() メソッドで実行ログを返すこと。',
     '以下の専門エージェントを実装すること。',
     '- 計算エージェント: 数学的計算に特化（calculator, unit_converter ツール）',
     '- 情報収集エージェント: 検索と要約に特化（search_web, summarize ツール）',
     '各エージェントでタスクを実行し、実行ログと最終結果を出力すること。'],
    'python3 custom_agent.py',
    '[計算エージェント] タスク: 100ドルを円とユーロに変換\nStep1: calculator("100 * 150") → 15000\nStep2: unit_converter(100,"USD","EUR") → 92\n結果: 100ドル = 15,000円 / 92ユーロ',
    "if __name__ == '__main__':\n    agent = Agent('計算専門', tools=['calculator', 'unit_converter'])\n    agent.run('100ドルを円とユーロに変換')")

story04 += make_bonus([
    'ツールの並列呼び出し（parallel tool use）の実装と性能比較。',
    'エラー発生時の自動リトライと代替ツール選択ロジックの実装。',
    'エージェントの実行ログをJSONファイルに保存する監査機能の作成。',
    'ユーザーの承認が必要なツール（人間参加型ループ）の実装。',
])

build_pdf('/Users/kawada/Desktop/42tokyo/Python_AI_04.pdf', story04)


# ============================================================
# Module 05 — Discordボットと外部サービス連携
# ============================================================
exercises_05 = [
    ('00', 'Discord bot 環境構築'),
    ('01', 'コマンドとイベント処理'),
    ('02', 'AI会話機能の統合'),
    ('03', 'WebスクレイピングとAI連携'),
    ('04', 'REST APIの活用'),
    ('05', 'Google Sheetsへの永続化'),
]

story05 = []
story05 += make_cover(5, 'Discordボットと外部サービス連携')
story05 += make_toc(exercises_05)
story05 += make_instructions('anthropic discord.py python-dotenv requests beautifulsoup4 gspread')
story05 += make_foreword(
    'このモジュールでは、Claude AI を Discord ボットに統合し、さらに Web スクレイピングや'
    'REST API・Google Sheets との連携を実装する。AI を実際のサービスに組み込む'
    'エンジニアリングスキルを習得することが目標である。',
    ['Discord bot の作成とサーバーへの接続',
     'スラッシュコマンドとメッセージイベントの実装',
     'Claude API を Discord ボットに統合した AI 会話機能',
     'requests / BeautifulSoup によるWebスクレイピング',
     'Google Sheets API を使ったデータ永続化']
)

story05 += make_ex('III','00','Discord bot 環境構築','ex00/','bot_setup.py','discord.py, python-dotenv',
    'Discord Developer Portal でボットを作成し、サーバーに接続するまでの基本セットアップを行え。',
    ['bot_setup.py を作成せよ。',
     'Discord Developer Portal でアプリケーションとボットを作成すること。',
     '.env に DISCORD_TOKEN を設定すること。',
     'discord.Client を初期化し、on_ready イベントで接続確認メッセージを出力すること。',
     'on_message イベントでメッセージを受信し、内容をターミナルに出力すること。',
     'ボットが "ping" と受け取ったら "pong!" と返信すること。'],
    'python3 bot_setup.py',
    'Logged in as MyBot#1234\n[受信] user123: ping\n[送信] pong!',
    "if __name__ == '__main__':\n    bot = discord.Client(intents=discord.Intents.default())\n    bot.run(os.getenv('DISCORD_TOKEN'))")

story05 += make_ex('IV','01','コマンドとイベント処理','ex01/','bot_commands.py','discord.py, python-dotenv',
    'スラッシュコマンドとプレフィックスコマンドを実装し、ボットを操作可能にせよ。',
    ['bot_commands.py を作成せよ。',
     'commands.Bot を使ってプレフィックス「!」のコマンドを実装すること。',
     '以下のコマンドを実装すること。',
     '- !hello: 挨拶メッセージを返す',
     '- !info: ボットの情報（稼働時間・サーバー数）を返す',
     '- !roll [面数]: ダイスを振って結果を返す（デフォルト6面）',
     'app_commands を使ったスラッシュコマンド /ping も実装すること。',
     'コマンドエラー時は適切なエラーメッセージを返すこと。'],
    'python3 bot_commands.py',
    'ユーザー: !hello\nBot: こんにちは！\nユーザー: !roll 20\nBot: 1〜20のダイスを振りました: 14',
    "if __name__ == '__main__':\n    bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())\n    bot.run(os.getenv('DISCORD_TOKEN'))")

story05 += make_ex('V','02','AI会話機能の統合','ex02/','bot_ai.py','discord.py, anthropic, python-dotenv',
    'Claude API を Discord ボットに統合し、チャンネルで AI と会話できるボットを作成せよ。',
    ['bot_ai.py を作成せよ。',
     'ユーザーごとに会話履歴を dict で管理し、文脈を保持すること。',
     'ボットへのメンション（@Bot）または DM でメッセージを受け取ったら Claude に送信すること。',
     '以下のコマンドも実装すること。',
     '- !reset: 自分の会話履歴をリセットする',
     '- !history: 自分の会話履歴の件数を表示する',
     'タイピングインジケーター（async with channel.typing()）を表示すること。',
     '2000文字を超えるレスポンスは分割して送信すること。'],
    'python3 bot_ai.py',
    'ユーザー: @Bot Pythonとは何ですか？\nBot: Pythonは...\nユーザー: !reset\nBot: 会話履歴をリセットしました。',
    "if __name__ == '__main__':\n    bot = AIBot()\n    bot.run(os.getenv('DISCORD_TOKEN'))")

story05 += make_ex('VI','03','WebスクレイピングとAI連携','ex03/','bot_scraper.py','requests, beautifulsoup4, anthropic',
    'requests と BeautifulSoup で Web データを取得し、Claude に要約・分析させるシステムを実装せよ。',
    ['scrape_and_analyze(url) 関数が定義されている bot_scraper.py を作成せよ。',
     'requests.get() で URL の HTML を取得すること。',
     'BeautifulSoup でテキストコンテンツを抽出すること（script, style タグは除外）。',
     '抽出したテキストを Claude に渡し、以下の分析を行わせること。',
     '- 記事の3行要約',
     '- キーワード5つの抽出',
     '- 内容の分類（ニュース / 技術 / エンタメ など）',
     'User-Agent ヘッダーを設定し、適切なエラーハンドリングを行うこと。'],
    'python3 bot_scraper.py "https://example.com/article"',
    'スクレイピング完了: 3,420文字を取得\n[要約] この記事はPythonの新機能について...\n[キーワード] Python, 3.13, 型ヒント, 非同期, パフォーマンス\n[分類] 技術記事',
    "if __name__ == '__main__':\n    import sys\n    scrape_and_analyze(sys.argv[1])")

story05 += make_ex('VII','04','REST APIの活用','ex04/','bot_api.py','requests, anthropic, python-dotenv',
    '外部 REST API からデータを取得し、Claude の回答に組み込むシステムを実装せよ。',
    ['bot_api.py を作成せよ。',
     '以下の REST API を使った関数を実装すること。',
     '- get_pokemon_info(name): PokeAPI からポケモン情報を取得',
     '- get_weather(city): OpenWeatherMap API から天気を取得（APIキーが必要）',
     '- get_github_user(username): GitHub API からユーザー情報を取得',
     'Claude にツールとして登録し、自然言語で質問できるようにすること。',
     'APIのレスポンスをキャッシュして不要なリクエストを減らすこと（TTL: 60秒）。',
     'レート制限に対応したリトライ処理を実装すること。'],
    'python3 bot_api.py',
    'ユーザー: ピカチュウについて教えて\nClaude → get_pokemon_info("pikachu")\nClaude: ピカチュウはでんきタイプのポケモンで...',
    "if __name__ == '__main__':\n    bot_api('ピカチュウについて教えて')")

story05 += make_ex('VIII','05','Google Sheetsへの永続化','ex05/','bot_sheets.py','gspread, anthropic, python-dotenv',
    'Google Sheets API を使って会話ログやクイズ結果を永続的に保存・読み込みするシステムを実装せよ。',
    ['bot_sheets.py を作成せよ。',
     'Google Cloud Console でサービスアカウントを作成し、認証情報を設定すること。',
     '以下の関数を実装すること。',
     '- save_log(user, message, response): 会話ログをシートに追記',
     '- load_history(user): ユーザーの会話履歴をシートから読み込む',
     '- save_quiz_result(user, score, total): クイズ結果を記録',
     '- get_ranking(): スコア上位5名のランキングを取得',
     'スプレッドシートIDは .env で管理すること。',
     '認証エラーや接続エラーを適切にハンドリングすること。'],
    'python3 bot_sheets.py',
    '会話ログ保存: user123 → シート行3に追記完了\nランキング取得:\n1位: alice (95点)\n2位: bob (87点)\n3位: carol (82点)',
    "if __name__ == '__main__':\n    save_log('user123', 'こんにちは', 'こんにちは！')\n    print(get_ranking())")

story05 += make_bonus([
    'Discord の Embed を使ったリッチなメッセージフォーマットの実装。',
    'ボタンやドロップダウンなどのインタラクティブコンポーネントの実装。',
    '複数サーバー対応のロールバックと権限管理システムの構築。',
    'Webhook を使ったリアルタイム通知システムの作成。',
])

build_pdf('/Users/kawada/Desktop/42tokyo/Python_AI_05.pdf', story05)


# ============================================================
# Module 06 — 実践AIアプリケーション開発
# ============================================================
exercises_06 = [
    ('00', 'RAGの概念と基礎実装'),
    ('01', 'ドキュメント解析AIの構築'),
    ('02', 'マルチモーダル処理'),
    ('03', 'AIワークフローの設計'),
    ('04', '自律型AIエージェントの完成'),
    ('05', '総合プロジェクト'),
]

story06 = []
story06 += make_cover(6, '実践AIアプリケーション開発')
story06 += make_toc(exercises_06)
story06 += make_instructions('anthropic python-dotenv requests pillow numpy')
story06 += make_foreword(
    'このモジュールは AI 講座の総仕上げである。RAG（検索拡張生成）、マルチモーダル処理、'
    'AI ワークフロー設計など、実際の開発現場で使われる高度な技術を習得する。'
    '最終課題ではこれまでの全技術を統合した独自の AI アプリケーションを構築せよ。',
    ['RAG によるドキュメント検索と回答精度の向上',
     'PDF・テキストファイルの解析と質問応答システムの構築',
     '画像をAPIに送信するマルチモーダル処理の実装',
     '複数のAI処理を連鎖させたパイプライン型ワークフローの設計',
     'モジュール01〜05の技術を統合した総合プロジェクトの制作']
)

story06 += make_ex('III','00','RAGの概念と基礎実装','ex00/','rag_basic.py','anthropic, numpy',
    'RAG（Retrieval-Augmented Generation）は、外部ドキュメントを検索して Claude の回答精度を'
    '高める手法である。ベクトル類似度を使った簡易 RAG を実装せよ。',
    ['rag_basic(query, documents) 関数が定義されている rag_basic.py を作成せよ。',
     '以下の簡易ベクトル化手法を実装すること（外部ライブラリなし）。',
     '- 単語の出現頻度（TF）をベクトルとして使用',
     '- コサイン類似度で最も関連するドキュメントを検索',
     '検索したドキュメントをコンテキストとして Claude に渡し、回答させること。',
     'コンテキストなし（通常）とRAGありの回答を比較して出力すること。',
     '少なくとも5件のサンプルドキュメントで動作確認すること。'],
    'python3 rag_basic.py',
    'クエリ: Pythonの型ヒントとは？\n[検索] 類似度Top1: "Python 3.5で導入された型アノテーション..."\n[通常回答] Pythonの型ヒントは...\n[RAG回答] 提供されたドキュメントによると、Python 3.5で...',
    "if __name__ == '__main__':\n    docs = ['Python 3.5で導入された型アノテーション...', ...]\n    rag_basic('Pythonの型ヒントとは？', docs)")

story06 += make_ex('IV','01','ドキュメント解析AIの構築','ex01/','doc_analyzer.py','anthropic, python-dotenv',
    'テキストファイルを読み込み、内容について自然言語で質問応答できるシステムを構築せよ。',
    ['DocumentQA クラスが定義されている doc_analyzer.py を作成せよ。',
     'load(filepath) メソッドでテキストファイルを読み込むこと。',
     '長いドキュメントはチャンク（1000文字程度）に分割して管理すること。',
     'ask(question) メソッドで関連チャンクを検索して Claude に質問すること。',
     'summary() メソッドでドキュメント全体の要約を生成すること。',
     'keywords() メソッドで重要キーワードをリスト形式で返すこと。',
     'サンプルの日本語テキストファイルで動作確認すること。'],
    'python3 doc_analyzer.py sample.txt',
    'ドキュメント読み込み完了: 8,432文字 / 9チャンク\n[要約] このドキュメントはPythonの基礎について...\n[質問] 変数とは何ですか？\n[回答] ドキュメントによると、変数とは...',
    "if __name__ == '__main__':\n    qa = DocumentQA()\n    qa.load('sample.txt')\n    print(qa.ask('変数とは何ですか？'))")

story06 += make_ex('V','02','マルチモーダル処理','ex02/','multimodal.py','anthropic, pillow',
    'Claude の Vision 機能を使って画像を解析するマルチモーダルアプリケーションを実装せよ。',
    ['multimodal(image_path, question) 関数が定義されている multimodal.py を作成せよ。',
     '画像ファイルを base64 エンコードして Claude に送信すること。',
     'messages の content に image と text を組み合わせて渡すこと。',
     '以下の機能を実装すること。',
     '- describe(image_path): 画像の内容を日本語で説明',
     '- extract_text(image_path): 画像内のテキストを抽出（OCR的な用途）',
     '- compare(image1, image2): 2枚の画像の違いを説明',
     '対応フォーマット: JPEG, PNG（最大5MB）のバリデーションを実装すること。'],
    'python3 multimodal.py photo.jpg "この画像に何が写っていますか？"',
    '画像読み込み完了: photo.jpg (1.2MB, 1920x1080)\n[説明] この画像には青空の下に...\n[テキスト抽出] "Hello World"\n処理時間: 2.3秒',
    "if __name__ == '__main__':\n    import sys\n    multimodal(sys.argv[1], sys.argv[2])")

story06 += make_ex('VI','03','AIワークフローの設計','ex03/','workflow.py','anthropic, python-dotenv',
    '複数の AI 処理を連鎖させたパイプライン型ワークフローを設計・実装せよ。'
    '各ステップの出力が次のステップの入力となる処理チェーンを構築する。',
    ['Pipeline クラスと Step クラスが定義されている workflow.py を作成せよ。',
     'Step は名前・プロンプトテンプレート・入出力の型を持つこと。',
     'Pipeline は複数の Step を連鎖させて実行すること。',
     '以下の記事生成ワークフローを実装すること。',
     '- Step1: トピックからアウトラインを生成',
     '- Step2: アウトラインから本文を生成',
     '- Step3: 本文を校正・改善',
     '- Step4: SEO向けタイトルと要約を生成',
     '各ステップの実行時間と出力を記録するログ機能を実装すること。'],
    'python3 workflow.py',
    'パイプライン開始: "AIの未来"について記事を生成\n[Step1] アウトライン生成... 1.2秒\n[Step2] 本文生成... 3.4秒\n[Step3] 校正... 2.1秒\n[Step4] タイトル生成... 0.8秒\n合計: 7.5秒 / 記事出力完了',
    "if __name__ == '__main__':\n    pipeline = Pipeline([Step('outline', ...), Step('draft', ...)])\n    pipeline.run('AIの未来')")

story06 += make_ex('VII','04','自律型AIエージェントの完成','ex04/','autonomous_agent.py','anthropic, python-dotenv',
    'モジュール03で学んだエージェント技術とモジュール04・05のツールを統合し、'
    '実用的な自律型 AI エージェントを完成させよ。',
    ['AutonomousAgent クラスが定義されている autonomous_agent.py を作成せよ。',
     '以下のすべてのツールを統合すること。',
     '- Web検索（モック）、計算、ファイル操作、時刻取得',
     '- テキスト要約、言語検出、感情分析',
     'エージェントはタスクを受け取り、計画を立ててから実行すること。',
     '実行前に「計画」を出力し、ユーザーの承認を得てから実行するモードを実装すること。',
     '実行履歴を JSON ファイルに保存すること。',
     '以下のタスクで動作確認すること。',
     '- 「来週の月曜日の日付を調べてメモに保存して」',
     '- 「Pythonの最新バージョンを調べて要約して」'],
    'python3 autonomous_agent.py',
    'タスク受信: "来週の月曜日の日付を調べてメモに保存"\n[計画]\n  1. get_current_time() で今日の日付を取得\n  2. 来週月曜日を計算\n  3. save_note() で保存\n承認しますか？ [y/n]: y\n[実行完了] memo.json に保存しました。',
    "if __name__ == '__main__':\n    agent = AutonomousAgent()\n    agent.run('来週の月曜日の日付を調べてメモに保存して')")

story06 += make_ex('VIII','05','総合プロジェクト','ex05/','project/',
    'numpy, pandas, anthropic, discord.py, requests, その他自由',
    'これまでのモジュール（01〜05）で学んだすべての技術を活用して、独自の AI アプリケーションを設計・実装せよ。',
    ['テーマは自由だが、以下の要件を満たすこと。',
     '- Claude API を核とした対話・分析・生成機能を持つこと',
     '- 少なくとも3つ以上の外部サービスまたはツールと連携すること',
     '- ユーザーが実際に使えるインターフェース（CLI / Discord / Web）を提供すること',
     '- エラーハンドリングと適切なログ出力を実装すること',
     '- README.md に使い方・アーキテクチャ・工夫した点を記述すること',
     '提案テーマ（自由に変更可）：',
     '- AIを活用した学習サポートボット',
     '- ニュース記事の自動収集・要約・Discord配信システム',
     '- コードレビューを自動化するCLIツール',
     '- 個人向けAIジャーナル（日記分析・感情トラッキング）'],
    'python3 project/main.py',
    '=== AI学習サポートボット ===\nようこそ！今日は何を学びますか？\nユーザー: Pythonのデコレータを教えて\nBot: デコレータは関数を拡張する仕組みです...',
    "if __name__ == '__main__':\n    app = MyAIApp()\n    app.start()")

story06 += make_bonus([
    '独自のベクトルデータベースを実装した高精度 RAG システムの構築。',
    'ストリーミングとリアルタイム UI を組み合わせた Web アプリケーションの作成。',
    'Fine-tuning 不要で Few-shot だけで特定タスクに特化させる手法の実験。',
    '複数の Claude インスタンスが協調して問題を解くマルチエージェントシステムの実装。',
])

build_pdf('/Users/kawada/Desktop/42tokyo/Python_AI_06.pdf', story06)

print('\n全PDFの生成が完了しました。')
