from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Japanese TTF font registration
pdfmetrics.registerFont(TTFont('STHeiti', '/System/Library/Fonts/STHeiti Medium.ttc', subfontIndex=0))

W, H = A4
FONT = 'STHeiti'
FONT_SERIF = 'STHeiti'
BLACK = colors.HexColor('#1a1a1a')
DARK = colors.HexColor('#222222')
GRAY = colors.HexColor('#888888')
CODE_BG = colors.HexColor('#2b2b2b')
WHITE = colors.white

def base_style(size=10, bold=False, color=BLACK, font=None):
    f = font or FONT
    return ParagraphStyle(
        'custom',
        fontName=f,
        fontSize=size,
        leading=size * 1.6,
        textColor=color,
        spaceAfter=2,
    )

def make_cover():
    elems = []
    elems.append(Spacer(1, 80*mm))
    elems.append(Paragraph('Piscine 101', ParagraphStyle('cover1', fontName=FONT_SERIF, fontSize=36, leading=50, textColor=BLACK, alignment=1)))
    elems.append(Spacer(1, 6*mm))
    elems.append(Paragraph('Python AI 02', ParagraphStyle('cover2', fontName=FONT_SERIF, fontSize=36, leading=50, textColor=BLACK, alignment=1)))
    elems.append(Spacer(1, 100*mm))
    summary_style = ParagraphStyle('summary', fontName=FONT, fontSize=8, leading=12, textColor=GRAY)
    elems.append(Table(
        [['Summary:', 'このドキュメントは、Piscine 101 の PYTHON AI 02\nモジュール用の課題である。']],
        colWidths=[25*mm, 120*mm],
        style=TableStyle([
            ('FONTNAME', (0,0), (-1,-1), FONT),
            ('FONTSIZE', (0,0), (-1,-1), 8),
            ('TEXTCOLOR', (0,0), (0,0), GRAY),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ])
    ))
    elems.append(PageBreak())
    return elems

def make_toc(exercises):
    elems = []
    title_style = ParagraphStyle('toc_title', fontName=FONT_SERIF, fontSize=22, leading=30, textColor=BLACK)
    elems.append(Paragraph('Contents', title_style))
    elems.append(HRFlowable(width='100%', thickness=1, color=BLACK))
    elems.append(Spacer(1, 4*mm))

    chapters = [
        ('I', 'Instructions', 2),
        ('II', 'Foreword', 3),
    ]
    for i, (ex_num, ex_title) in enumerate(exercises):
        roman = ['III','IV','V','VI','VII','VIII'][i]
        chapters.append((roman, f'Exercise {ex_num} : {ex_title}', 4 + i*2))

    toc_style = ParagraphStyle('toc_row', fontName=FONT, fontSize=11, leading=22, textColor=BLACK)
    page_style = ParagraphStyle('toc_pg', fontName=FONT, fontSize=11, leading=22, textColor=GRAY, alignment=2)
    for roman, title, pg in chapters:
        row = [[Paragraph(roman, toc_style), Paragraph(title, toc_style), Paragraph(str(pg), page_style)]]
        t = Table(row, colWidths=[15*mm, 130*mm, 25*mm])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ]))
        elems.append(t)
    elems.append(PageBreak())
    return elems

def chapter_header(roman, title):
    elems = []
    ch_style = ParagraphStyle('ch', fontName=FONT_SERIF, fontSize=18, leading=26, textColor=BLACK)
    t_style = ParagraphStyle('cht', fontName=FONT_SERIF, fontSize=16, leading=22, textColor=BLACK)
    elems.append(Paragraph(f'Chapter {roman}', ch_style))
    elems.append(Paragraph(title, t_style))
    elems.append(HRFlowable(width='100%', thickness=1, color=BLACK))
    elems.append(Spacer(1, 4*mm))
    return elems

def make_instructions():
    elems = []
    elems += chapter_header('I', 'Instructions')
    body = ParagraphStyle('body', fontName=FONT, fontSize=10, leading=18, textColor=BLACK)
    bullet = ParagraphStyle('bullet', fontName=FONT, fontSize=10, leading=18, textColor=BLACK, leftIndent=10)
    items = [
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
    ]
    for item in items:
        elems.append(Paragraph(f'• {item}', bullet))

    elems.append(Spacer(1, 4*mm))
    code_lines = [
        'python3 -m venv myenv',
        'source myenv/bin/activate',
        'pip install anthropic python-dotenv',
    ]
    code_data = [['\n'.join(code_lines)]]
    code_table = Table(code_data, colWidths=[160*mm])
    code_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
        ('FONTNAME', (0,0), (-1,-1), FONT),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('TEXTCOLOR', (0,0), (-1,-1), WHITE),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    elems.append(code_table)
    elems.append(Spacer(1, 4*mm))

    main_code = 'if __name__ == \'__main__\':\n    your_function( whatever, parameter, is, required )'
    main_table = Table([[main_code]], colWidths=[160*mm])
    main_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
        ('FONTNAME', (0,0), (-1,-1), FONT),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('TEXTCOLOR', (0,0), (-1,-1), WHITE),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    elems.append(Paragraph('提出ファイルの中に、以下のようなコードを必ず記載すること。', body))
    elems.append(Spacer(1, 2*mm))
    elems.append(main_table)
    elems.append(PageBreak())
    return elems

def make_foreword():
    elems = []
    elems += chapter_header('II', 'Foreword')
    body = ParagraphStyle('body', fontName=FONT, fontSize=10, leading=18, textColor=BLACK)
    bullet = ParagraphStyle('bullet', fontName=FONT, fontSize=10, leading=18, textColor=BLACK, leftIndent=10)
    elems.append(Paragraph(
        'Claude API は、Anthropic が提供する大規模言語モデル（LLM）へのインターフェースである。'
        'このモジュールでは、Python を使って Claude API の基礎を段階的に学ぶ。'
        '環境構築からはじめ、APIの呼び出し・メッセージ構造・パラメータ制御・'
        'ストリーミング出力・エラーハンドリングまで、実践的な課題を通じて習得することを目標とする。',
        body
    ))
    elems.append(Spacer(1, 4*mm))
    elems.append(Paragraph('Claude API を使った開発の基本フロー：', body))
    for item in [
        'APIキーの取得と環境変数への設定',
        'anthropic クライアントの初期化',
        'messages.create() でメッセージを送信',
        'レスポンスからテキストを取得・表示',
    ]:
        elems.append(Paragraph(f'• {item}', bullet))
    elems.append(PageBreak())
    return elems

def make_exercise(roman, ex_num, title, dir_name, file_name, libraries, description, requirements, example_input, example_output, main_call):
    elems = []
    elems += chapter_header(roman, f'Exercise {ex_num} : {title}')

    # Info table (dark header)
    info_header = Table(
        [[f'Exercise {ex_num}'], [title]],
        colWidths=[160*mm],
    )
    info_header.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), DARK),
        ('TEXTCOLOR', (0,0), (-1,-1), WHITE),
        ('FONTNAME', (0,0), (-1,-1), FONT),
        ('FONTSIZE', (0,0), (0,0), 11),
        ('FONTSIZE', (0,1), (0,1), 11),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    elems.append(info_header)

    info_rows = [
        ['提出するディレクトリ', f': {dir_name}'],
        ['提出するファイル', f': {file_name}'],
        ['使用可能なライブラリ', f': {libraries}'],
    ]
    info_table = Table(info_rows, colWidths=[50*mm, 110*mm])
    info_table.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), FONT),
        ('FONTSIZE', (0,0), (-1,-1), 10),
        ('TEXTCOLOR', (0,0), (-1,-1), BLACK),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (0,-1), 4),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
    ]))
    elems.append(info_table)
    elems.append(Spacer(1, 4*mm))

    body = ParagraphStyle('body', fontName=FONT, fontSize=10, leading=18, textColor=BLACK)
    bullet = ParagraphStyle('bullet', fontName=FONT, fontSize=10, leading=18, textColor=BLACK, leftIndent=10)

    elems.append(Paragraph(description, body))
    elems.append(Spacer(1, 3*mm))

    for req in requirements:
        if req.startswith('-'):
            elems.append(Paragraph(f'  {req}', bullet))
        else:
            elems.append(Paragraph(f'• {req}', bullet))

    elems.append(Spacer(1, 3*mm))
    elems.append(Paragraph('例）', body))

    code_str = f'?>{example_input}\n{example_output}\n?>'
    code_table = Table([[code_str]], colWidths=[160*mm])
    code_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
        ('FONTNAME', (0,0), (-1,-1), FONT),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('TEXTCOLOR', (0,0), (-1,-1), WHITE),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    elems.append(code_table)
    elems.append(Spacer(1, 3*mm))

    elems.append(Paragraph('• 定義した関数を以下のように呼び出すこと。', bullet))
    main_table = Table([[main_call]], colWidths=[160*mm])
    main_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
        ('FONTNAME', (0,0), (-1,-1), FONT),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('TEXTCOLOR', (0,0), (-1,-1), WHITE),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    elems.append(main_table)
    elems.append(PageBreak())
    return elems

def make_bonus():
    elems = []
    elems += chapter_header('IX', 'Bonus part')
    bullet = ParagraphStyle('bullet', fontName=FONT, fontSize=10, leading=18, textColor=BLACK, leftIndent=10)
    elems.append(Paragraph('ボーナスポイントとして加味される機能の例：', ParagraphStyle('body', fontName=FONT, fontSize=10, leading=18)))
    for item in [
        'ストリーミングとプログレスバーを組み合わせたリッチなターミナルUIの実装。',
        '複数の Claude モデル（claude-3-5-haiku など）の応答速度・品質を比較するベンチマーク。',
        'レート制限に対応した自動リトライとバックオフ処理の実装。',
        'レスポンスの token 使用量を記録・集計する使用量トラッカーの作成。',
    ]:
        elems.append(Paragraph(f'• {item}', bullet))
    return elems

exercises = [
    ('00', '環境構築とAPIキー設定'),
    ('01', 'はじめてのAPI呼び出し'),
    ('02', 'メッセージ構造の理解'),
    ('03', 'パラメータ調整と出力制御'),
    ('04', 'ストリーミング出力の実装'),
    ('05', 'エラーハンドリング'),
]

doc = SimpleDocTemplate(
    '/Users/kawada/Desktop/42tokyo/Python_AI_02.pdf',
    pagesize=A4,
    leftMargin=25*mm, rightMargin=25*mm,
    topMargin=20*mm, bottomMargin=20*mm,
)

story = []
story += make_cover()
story += make_toc(exercises)
story += make_instructions()
story += make_foreword()

# Ex00
story += make_exercise(
    'III', '00', '環境構築とAPIキー設定',
    'ex00/', 'setup_check.py', 'anthropic, python-dotenv',
    '全ての課題の土台となる開発環境を構築せよ。APIキーを安全に管理しながら、'
    'Claude APIへの接続を確認することがこの課題の目標である。',
    [
        'setup_check 関数が定義されている setup_check.py を作成せよ。',
        '.env ファイルに ANTHROPIC_API_KEY を設定すること。（.env はリポジトリに含めないこと）',
        'python-dotenv を使って .env からAPIキーを読み込むこと。',
        'anthropic.Anthropic() クライアントを初期化し、Claude へ簡単なテストメッセージを送ること。',
        'APIキーが未設定の場合は適切なエラーメッセージを出力して終了すること。',
        '接続成功時は "Connection OK" と Claude のモデル名を出力すること。',
    ],
    'python3 setup_check.py',
    'ANTHROPIC_API_KEY: sk-ant-api...（先頭10文字）\nConnection OK\nModel: claude-3-5-haiku-20241022',
    "if __name__ == '__main__':\n    setup_check()"
)

# Ex01
story += make_exercise(
    'IV', '01', 'はじめてのAPI呼び出し',
    'ex01/', 'hello_claude.py', 'anthropic',
    'anthropic ライブラリを使って Claude にメッセージを送り、返答を受け取る最も基本的な操作を実装せよ。',
    [
        'hello_claude(prompt) 関数が定義されている hello_claude.py を作成せよ。',
        'client.messages.create() を使ってメッセージを送信すること。',
        'モデルは claude-3-5-haiku-20241022 を使用すること。',
        'max_tokens は 256 に設定すること。',
        'レスポンスのテキスト部分のみを標準出力に出力すること。',
        'コマンドライン引数からプロンプトを受け取れるようにすること。（引数がない場合はデフォルト文字列を使用）',
    ],
    'python3 hello_claude.py "Pythonとは何ですか？一言で教えてください。"',
    'Pythonは、シンプルで読みやすい構文を持つ汎用プログラミング言語です。',
    "if __name__ == '__main__':\n    import sys\n    prompt = sys.argv[1] if len(sys.argv) > 1 else 'こんにちは！'\n    hello_claude(prompt)"
)

# Ex02
story += make_exercise(
    'V', '02', 'メッセージ構造の理解',
    'ex02/', 'message_roles.py', 'anthropic',
    'Claude API のメッセージは "role"（user / assistant）と "content" で構成される。'
    'この構造を理解し、システムプロンプトとユーザーメッセージを使い分ける実装を行え。',
    [
        'message_roles() 関数が定義されている message_roles.py を作成せよ。',
        'system パラメータに「あなたは丁寧な日本語で返答するアシスタントです」と設定すること。',
        'messages リストに {"role": "user", "content": "..."} 形式でメッセージを渡すこと。',
        '以下の3種類のメッセージをそれぞれ送信し、結果を出力すること。',
        '- 「今日の気分はどうですか？」（日常会話）',
        '- 「Pythonのリスト内包表記を簡単に説明してください。」（技術質問）',
        '- 「1から10の合計を計算してください。」（計算タスク）',
        '各レスポンスの前に "--- [質問番号] ---" を表示すること。',
    ],
    'python3 message_roles.py',
    '--- [1] ---\nお気遣いありがとうございます。本日も元気にお手伝いいたします！\n--- [2] ---\nリスト内包表記は [式 for 変数 in イテラブル] の形式で...\n--- [3] ---\n1から10の合計は55です。',
    "if __name__ == '__main__':\n    message_roles()"
)

# Ex03
story += make_exercise(
    'VI', '03', 'パラメータ調整と出力制御',
    'ex03/', 'params_control.py', 'anthropic',
    'Claude API には出力を制御する複数のパラメータが存在する。'
    'max_tokens と temperature の効果を実験し、用途に応じた使い分けを理解せよ。',
    [
        'params_control() 関数が定義されている params_control.py を作成せよ。',
        '同じプロンプト「面白いアイデアを1つ提案してください」を以下の3パターンで送信すること。',
        '- temperature=0.0（決定論的）, max_tokens=100',
        '- temperature=1.0（創造的）,  max_tokens=100',
        '- temperature=1.0（創造的）,  max_tokens=30（短い出力）',
        '各パターンのパラメータと応答を出力すること。',
        '3回の実行結果を比較し、temperature による変化をコメントとして出力すること。',
    ],
    'python3 params_control.py',
    '[temperature=0.0, max_tokens=100]\n毎日の振り返り日記をつけることをお勧めします...\n\n[temperature=1.0, max_tokens=100]\n空中庭園つきの移動式図書館カフェはいかがでしょうか...\n\n[temperature=1.0, max_tokens=30]\n宇宙をテーマにした謎解きカフェはいかが...\n\n[考察] temperature が高いほど多様で創造的な出力が得られる。',
    "if __name__ == '__main__':\n    params_control()"
)

# Ex04
story += make_exercise(
    'VII', '04', 'ストリーミング出力の実装',
    'ex04/', 'streaming.py', 'anthropic',
    'ストリーミングAPIを使うと、Claude の応答をリアルタイムに受け取ることができる。'
    '通常のAPIと比較しながら、ストリーミング実装を習得せよ。',
    [
        'streaming(prompt) 関数が定義されている streaming.py を作成せよ。',
        'client.messages.stream() コンテキストマネージャを使ってストリーミングを実装すること。',
        'テキストチャンクが届くたびに print(chunk, end="", flush=True) で出力すること。',
        'ストリーミング完了後に改行と "（完了）" を出力すること。',
        '通常の messages.create() と所要時間を比較して出力すること。',
        'コマンドライン引数からプロンプトを受け取れるようにすること。',
    ],
    'python3 streaming.py "Pythonの歴史を3文で説明してください。"',
    'Pythonは1991年にGuido van Rossumが開発した...\nシンプルで読みやすい文法が特徴であり...\n現在ではAI・Web開発などで広く使われています。\n（完了）\n通常API: 1.82秒 / ストリーミング: 初文字まで0.43秒',
    "if __name__ == '__main__':\n    import sys\n    prompt = sys.argv[1] if len(sys.argv) > 1 else 'こんにちは！'\n    streaming(prompt)"
)

# Ex05
story += make_exercise(
    'VIII', '05', 'エラーハンドリング',
    'ex05/', 'error_handler.py', 'anthropic',
    'APIを使った開発では、様々なエラーへの対応が不可欠である。'
    '主要なエラータイプを理解し、堅牢なコードを書く方法を習得せよ。',
    [
        'safe_call(prompt, api_key=None) 関数が定義されている error_handler.py を作成せよ。',
        '以下のエラーを適切にキャッチし、わかりやすいメッセージを出力すること。',
        '- anthropic.AuthenticationError：APIキーが無効な場合',
        '- anthropic.RateLimitError：レート制限に達した場合（3回までリトライ）',
        '- anthropic.APIConnectionError：ネットワーク接続エラーの場合',
        '- anthropic.BadRequestError：不正なリクエストの場合',
        'RateLimitError の場合は指数バックオフ（1秒, 2秒, 4秒）でリトライすること。',
        '全てのエラーはログ形式（[ERROR] メッセージ）で出力すること。',
    ],
    'python3 error_handler.py',
    '[OK] Response: Pythonは汎用プログラミング言語です。\n--- 無効なAPIキーでテスト ---\n[ERROR] 認証エラー: APIキーが無効です。ANTHROPIC_API_KEY を確認してください。\n--- レート制限テスト（モック） ---\n[RETRY 1/3] レート制限。1秒後にリトライ...\n[RETRY 2/3] レート制限。2秒後にリトライ...\n[OK] Response: リトライ成功！',
    "if __name__ == '__main__':\n    safe_call('Pythonとは何ですか？')\n    safe_call('テスト', api_key='invalid-key')"
)

story += make_bonus()

doc.build(story)
print('PDF generated: Python_AI_02.pdf')
