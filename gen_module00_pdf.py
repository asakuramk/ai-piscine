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

W, H = A4
FONT       = 'STHeiti'
BLACK      = colors.HexColor('#1a1a1a')
DARK       = colors.HexColor('#222222')
GRAY       = colors.HexColor('#888888')
CODE_BG    = colors.HexColor('#2b2b2b')
WHITE      = colors.white

def ps(size=10, bold=False, color=BLACK, indent=0, align=0):
    return ParagraphStyle('s', fontName=FONT, fontSize=size,
                          leading=size*1.7, textColor=color,
                          leftIndent=indent, alignment=align)

def chapter_header(roman, title):
    elems = []
    elems.append(Paragraph(f'Chapter {roman}', ps(18)))
    elems.append(Paragraph(title, ps(16)))
    elems.append(HRFlowable(width='100%', thickness=1, color=BLACK))
    elems.append(Spacer(1, 4*mm))
    return elems

def code_block(text):
    t = Table([[text]], colWidths=[160*mm])
    t.setStyle(TableStyle([
        ('BACKGROUND',    (0,0), (-1,-1), CODE_BG),
        ('FONTNAME',      (0,0), (-1,-1), FONT),
        ('FONTSIZE',      (0,0), (-1,-1), 9),
        ('TEXTCOLOR',     (0,0), (-1,-1), WHITE),
        ('TOPPADDING',    (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING',   (0,0), (-1,-1), 10),
    ]))
    return t

def make_cover():
    elems = []
    elems.append(Spacer(1, 80*mm))
    elems.append(Paragraph('Piscine 101', ps(36, align=1)))
    elems.append(Spacer(1, 6*mm))
    elems.append(Paragraph('Python AI 01', ps(36, align=1)))
    elems.append(Spacer(1, 100*mm))
    elems.append(Table(
        [['Summary:', 'このドキュメントは、Piscine 101 の PYTHON AI 01\nモジュール用の課題である。']],
        colWidths=[25*mm, 120*mm],
        style=TableStyle([
            ('FONTNAME',  (0,0), (-1,-1), FONT),
            ('FONTSIZE',  (0,0), (-1,-1), 8),
            ('TEXTCOLOR', (0,0), (0,0),   GRAY),
            ('VALIGN',    (0,0), (-1,-1), 'TOP'),
        ])
    ))
    elems.append(PageBreak())
    return elems

exercises = [
    ('00', 'Hello NumPy!'),
    ('01', '配列と行列演算'),
    ('02', 'データの読み込みと前処理'),
    ('03', '線形回帰'),
    ('04', '分類'),
    ('05', 'ニューラルネットワーク基礎'),
    ('06', 'モデル評価'),
    ('07', 'ミニプロジェクト'),
]

def make_toc():
    elems = []
    elems.append(Paragraph('Contents', ps(22)))
    elems.append(HRFlowable(width='100%', thickness=1, color=BLACK))
    elems.append(Spacer(1, 4*mm))
    chapters = [('I','Instructions',2), ('II','Foreword',3)]
    romans = ['III','IV','V','VI','VII','VIII','IX','X']
    for i,(num,title) in enumerate(exercises):
        chapters.append((romans[i], f'Exercise {num} : {title}', 4+i*2))
    for roman, title, pg in chapters:
        row = [[Paragraph(roman, ps(11)), Paragraph(title, ps(11)), Paragraph(str(pg), ps(11, align=2))]]
        t = Table(row, colWidths=[15*mm, 130*mm, 25*mm])
        t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
        elems.append(t)
    elems.append(PageBreak())
    return elems

def make_instructions():
    elems = []
    elems += chapter_header('I', 'Instructions')
    bullet = ps(10, indent=10)
    items = [
        '課題に関する噂に惑わされないよう気をつけ、信用しないこと。',
        'この書類は、提出前に変更になる可能性があるため、気をつけること。',
        'ファイルとディレクトリへの権限があることを、あらかじめ確認すること。',
        'すべての課題は、提出手順に従い行うこと。',
        '課題の確認と評価は、あなたの周りにいる受験者により行われる。',
        '課題は、簡単なものから徐々に難しくなるように並べられている。',
        '課題で指定されていないものは、どんなファイルもディレクトリ内に置かないこと。',
        '各問題で Python のバージョン指定がない場合は python3.9 以上を使用すること。',
        'グローバルスコープに変数やコードを記載しないこと（import を除く）。',
        'プログラムの例外処理を行うこと。',
        '各問題に取り組む際は Virtualenv を使用すること。',
    ]
    for item in items:
        elems.append(Paragraph(f'• {item}', bullet))
    elems.append(Spacer(1, 4*mm))
    elems.append(code_block('python3 -m venv myenv\nsource myenv/bin/activate\npip install numpy pandas scikit-learn matplotlib'))
    elems.append(Spacer(1, 4*mm))
    elems.append(Paragraph('提出ファイルの中に、以下のようなコードを必ず記載すること。', ps(10)))
    elems.append(Spacer(1, 2*mm))
    elems.append(code_block("if __name__ == '__main__':\n    your_function( whatever, parameter, is, required )"))
    elems.append(PageBreak())
    return elems

def make_foreword():
    elems = []
    elems += chapter_header('II', 'Foreword')
    elems.append(Paragraph(
        '人工知能（AI）と機械学習（Machine Learning）は、現代のソフトウェア開発において欠かせない'
        '技術となっている。このモジュールでは、Python を使って AI・機械学習の基礎を段階的に学ぶ。'
        'NumPy による数値計算から始まり、scikit-learn を用いた機械学習モデルの実装まで、'
        '実践的な課題を通じて習得することを目標とする。', ps(10)))
    elems.append(Spacer(1, 4*mm))
    elems.append(Paragraph('機械学習の基本的な流れ：', ps(10)))
    for item in ['データの収集・前処理', 'モデルの選択・学習', 'モデルの評価・改善', '予測・推論']:
        elems.append(Paragraph(f'• {item}', ps(10, indent=10)))
    elems.append(PageBreak())
    return elems

def make_ex(roman, ex_num, title, dir_name, file_name, libraries,
            description, requirements, example_input, example_output, main_call):
    elems = []
    elems += chapter_header(roman, f'Exercise {ex_num} : {title}')

    # dark header table
    hdr = Table([[f'Exercise {ex_num}'], [title]], colWidths=[160*mm])
    hdr.setStyle(TableStyle([
        ('BACKGROUND', (0,0),(-1,-1), DARK),
        ('TEXTCOLOR',  (0,0),(-1,-1), WHITE),
        ('FONTNAME',   (0,0),(-1,-1), FONT),
        ('FONTSIZE',   (0,0),(-1,-1), 11),
        ('ALIGN',      (0,0),(-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0),(-1,-1), 6),
        ('BOTTOMPADDING',(0,0),(-1,-1), 6),
    ]))
    elems.append(hdr)

    info = Table(
        [['提出するディレクトリ', f': {dir_name}'],
         ['提出するファイル',     f': {file_name}'],
         ['使用可能なライブラリ', f': {libraries}']],
        colWidths=[50*mm, 110*mm])
    info.setStyle(TableStyle([
        ('FONTNAME',  (0,0),(-1,-1), FONT),
        ('FONTSIZE',  (0,0),(-1,-1), 10),
        ('TOPPADDING',(0,0),(-1,-1), 5),
        ('BOTTOMPADDING',(0,0),(-1,-1), 5),
        ('LEFTPADDING',(0,0),(0,-1), 4),
        ('BOX',       (0,0),(-1,-1), 0.5, colors.HexColor('#cccccc')),
        ('INNERGRID', (0,0),(-1,-1), 0.5, colors.HexColor('#cccccc')),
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

def make_bonus():
    elems = []
    elems += chapter_header('XI', 'Bonus part')
    for item in [
        'Deep Learning フレームワーク（TensorFlow / PyTorch）を使った実装。',
        'Streamlit を使ったインタラクティブなダッシュボードの作成。',
        'アンサンブル学習の独自実装。',
        '自然言語処理（NLP）への応用。',
        '画像認識タスクへの挑戦。',
    ]:
        elems.append(Paragraph(f'• {item}', ps(10, indent=10)))
    return elems

# ---- build ----
doc = SimpleDocTemplate(
    '/Users/kawada/Desktop/42tokyo/Python_AI_01_new.pdf',
    pagesize=A4,
    leftMargin=25*mm, rightMargin=25*mm,
    topMargin=20*mm, bottomMargin=20*mm,
)

story = []
story += make_cover()
story += make_toc()
story += make_instructions()
story += make_foreword()

story += make_ex('III','00','Hello NumPy!','ex00/','numpy_hello.py','numpy',
    'NumPy は Python の数値計算ライブラリであり、AI・機械学習の基盤となる。まずは NumPy の基本的な操作を身につけよ。',
    ['numpy_hello 関数が定義されている numpy_hello.py を作成せよ。',
     '関数の中で以下の操作を行い、結果を標準出力に出力すること。',
     '- 1次元配列 [1, 2, 3, 4, 5] を作成し出力する',
     '- その配列の shape、dtype、sum、mean を出力する',
     '- 各要素を2乗した新しい配列を出力する',
     '例を参考にして、同じ出力になるようにすること。'],
    'python3 numpy_hello.py',
    'Array: [1 2 3 4 5]\nShape: (5,)\nDtype: int64\nSum: 15\nMean: 3.0\nSquared: [ 1  4  9 16 25]',
    "if __name__ == '__main__':\n    numpy_hello()")

story += make_ex('IV','01','配列と行列演算','ex01/','array_ops.py','numpy',
    '行列演算は機械学習の根幹をなす。NumPy を使った配列操作と行列演算をマスターせよ。',
    ['array_ops 関数が定義されている array_ops.py を作成せよ。',
     '関数の中で以下の操作を実装すること。',
     '- 3x3 の単位行列（identity matrix）を作成し出力する',
     '- ランダムな 3x3 行列（seed=42）を作成し、その転置行列を出力する',
     '- 2つの行列の行列積（dot product）を計算し出力する',
     '- ランダム配列の要素を上位3つ、そのインデックスとともに出力する'],
    'python3 array_ops.py',
    'Identity matrix:\n[[1. 0. 0.]\n [0. 1. 0.]\n [0. 0. 1.]]\nTop 3 values: [0.95 0.87 0.73]\nTop 3 indices: [1 7 2]',
    "if __name__ == '__main__':\n    array_ops()")

story += make_ex('V','02','データの読み込みと前処理','ex02/','data_prep.py','numpy, pandas, sklearn',
    '機械学習では、データの前処理が非常に重要なステップである。pandas を使ったデータ読み込みと sklearn を使った前処理を学ぶ。',
    ['data_prep 関数が定義されている data_prep.py を作成せよ。',
     'sklearn.datasets の load_iris() を使って Iris データセットを読み込むこと。',
     '以下の情報を標準出力に出力すること。',
     '- データの形状（shape）',
     '- 各特徴量の平均値と標準偏差',
     '- クラスラベルの種類と各クラスのサンプル数',
     'StandardScaler を用いて特徴量を標準化し、標準化後の平均と標準偏差を出力すること。',
     'train_test_split でデータを訓練用（80%）とテスト用（20%）に分割すること。（random_state=42）'],
    'python3 data_prep.py',
    "Dataset shape: (150, 4)\nFeature means: [5.84 3.06 3.76 1.20]\nClasses: ['setosa' 'versicolor' 'virginica']\nAfter scaling - Mean: ~0.00, Std: ~1.00\nTrain shape: (120, 4), Test shape: (30, 4)",
    "if __name__ == '__main__':\n    data_prep()")

story += make_ex('VI','03','線形回帰','ex03/','linear_reg.py','numpy, sklearn, matplotlib',
    '線形回帰は最も基本的な機械学習アルゴリズムの一つである。入力変数と出力変数の線形関係をモデル化する。',
    ['linear_reg 関数が定義されている linear_reg.py を作成せよ。',
     'make_regression() でデータを生成すること。（n_samples=100, n_features=1, noise=20, random_state=42）',
     'データを訓練用（80%）とテスト用（20%）に分割すること。（random_state=42）',
     'LinearRegression モデルを訓練し、以下を出力すること。',
     '- 係数（coefficient）と切片（intercept）',
     '- 訓練・テストデータの MSE（Mean Squared Error）',
     '- テストデータの R2 スコア',
     '散布図と回帰直線を描画し regression_plot.png として保存すること。'],
    'python3 linear_reg.py',
    'Coefficient: 42.12\nIntercept: 1.85\nTrain MSE: 387.42\nTest MSE: 412.76\nR2 Score: 0.89\nPlot saved: regression_plot.png',
    "if __name__ == '__main__':\n    linear_reg()")

story += make_ex('VII','04','分類','ex04/','classifier.py','numpy, sklearn',
    '分類は、入力データをカテゴリに振り分ける機械学習タスクである。複数の分類アルゴリズムを比較し、それぞれの特性を理解せよ。',
    ['classifier 関数が定義されている classifier.py を作成せよ。',
     'Iris データセットを読み込み train_test_split で分割すること。（test_size=0.2, random_state=42）',
     '以下の3つの分類器を学習・評価し、精度（accuracy）を比較すること。',
     '- KNeighborsClassifier（n_neighbors=5）',
     '- DecisionTreeClassifier（random_state=42）',
     '- RandomForestClassifier（n_estimators=100, random_state=42）',
     '最も精度の高い分類器名を出力すること。',
     '最良の分類器の classification_report を出力すること。'],
    'python3 classifier.py',
    'KNN Accuracy: 0.9667\nDecision Tree Accuracy: 0.9667\nRandom Forest Accuracy: 1.0000\nBest classifier: RandomForestClassifier',
    "if __name__ == '__main__':\n    classifier()")

story += make_ex('VIII','05','ニューラルネットワーク基礎','ex05/','neural_net.py','numpy, sklearn, matplotlib',
    'ニューラルネットワークは、人間の脳の神経回路を模倣した機械学習モデルである。sklearn の MLPClassifier を用いて基礎を学ぶ。',
    ['neural_net 関数が定義されている neural_net.py を作成せよ。',
     'make_moons（n_samples=1000, noise=0.2, random_state=42）でデータを生成すること。',
     'StandardScaler で特徴量を標準化すること。',
     '以下の構成で MLPClassifier を学習すること。',
     '- hidden_layer_sizes=(64, 32)',
     '- activation="relu"',
     '- max_iter=500, random_state=42',
     '訓練・テストの精度を出力すること。',
     '損失曲線（loss_curve_）を matplotlib で描画し loss_curve.png として保存すること。'],
    'python3 neural_net.py',
    'Training Accuracy: 0.9888\nTest Accuracy: 0.9760\nLoss curve saved: loss_curve.png',
    "if __name__ == '__main__':\n    neural_net()")

story += make_ex('IX','06','モデル評価','ex06/','evaluation.py','numpy, sklearn, matplotlib',
    'モデルの評価は機械学習の中で非常に重要なステップである。過学習（overfitting）を検出し、適切なモデルを選択するための手法を学ぶ。',
    ['evaluation 関数が定義されている evaluation.py を作成せよ。',
     'Breast Cancer データセット（load_breast_cancer）を使用すること。',
     'RandomForestClassifier（n_estimators=100, random_state=42）を使用すること。',
     '以下の評価を実施し結果を出力すること。',
     '- 5-Fold Cross Validation スコア（mean ± std）',
     '- Confusion Matrix',
     '- ROC 曲線の AUC スコア',
     'Learning Curve を描画し learning_curve.png として保存すること。'],
    'python3 evaluation.py',
    'Cross Validation Scores: [0.96 0.97 0.95 0.96 0.98]\nCV Mean: 0.964 +/- 0.010\nAUC Score: 0.9981\nLearning curve saved: learning_curve.png',
    "if __name__ == '__main__':\n    evaluation()")

story += make_ex('X','07','ミニプロジェクト — タイタニック生存予測','ex07/','titanic.py','numpy, pandas, sklearn',
    'これまで学んだ全ての技術を組み合わせて、実際のデータセットで予測モデルを構築せよ。Titanic データセットを使用し、乗客情報から生存/死亡を予測する二値分類問題に取り組む。',
    ['titanic 関数が定義されている titanic.py を作成せよ。',
     'sklearn.datasets の fetch_openml("titanic", version=1) を使用すること。',
     'データの前処理を行うこと（欠損値処理・カテゴリエンコーディング・スケーリング）。',
     '少なくとも2つの異なるモデルを学習・比較すること。',
     'GridSearchCV を使ってハイパーパラメータをチューニングすること。',
     '最良モデルのテスト精度・分類レポート・混同行列を出力すること。',
     '特徴量重要度を棒グラフで可視化し feature_importance.png として保存すること。'],
    'python3 titanic.py',
    'Best Model: RandomForestClassifier\nTest Accuracy: 0.8324\nAUC Score: 0.8901\nPlot saved: feature_importance.png',
    "if __name__ == '__main__':\n    titanic()")

story += make_bonus()

doc.build(story)
print('PDF generated: Python_AI_01_new.pdf')
