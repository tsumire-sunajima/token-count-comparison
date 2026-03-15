# AIプロバイダ別トークン数比較

3つのAIプロバイダ（OpenAI / Google Gemini / Anthropic Claude）に同一の日本語テキストファイルを送信し、APIレスポンスから入力トークン数を取得して比較した。

## 検証条件

- **対象テキスト**: Claude Opus で生成した9種類の日本語テキスト（ひらがな文、技術文書、ニュース、法律文、文学、ビジネス、レシピ、SNS風など）
- **プロンプト**: システムメッセージ + ファイル内容を送り「OK」とだけ返すよう指示
- **検証モデル**:
  - OpenAI: gpt-5.4, gpt-5.2, gpt-5.1, gpt-5-mini
  - Google Gemini: gemini-3.1-pro-preview, gemini-3.1-flash-lite-preview, gemini-3-flash-preview, gemini-2.5-pro, gemini-2.5-flash, gemini-2.5-flash-lite
  - Anthropic Claude: claude-opus-4-6, claude-sonnet-4-6, claude-sonnet-4-5, claude-haiku-4-5

## 結果

同一プロバイダ内ではモデルが異なってもトークン数はほぼ同一だったため、代表値で比較する。

| ファイル | 文字数 | Claude | OpenAI | Gemini |
|---------|------:|-------:|-------:|-------:|
| sample_1_hiragana.txt | 971 | 960 | 800 | 591 |
| sample_2_kanji_technical.txt | 864 | 808 | 736 | 497 |
| sample_3_mixed.txt | 936 | 774 | 635 | 466 |
| sample_A_news.txt | 966 | 962 | 879 | 659 |
| sample_B_legal.txt | 865 | 858 | 750 | 570 |
| sample_C_literary.txt | 783 | 842 | 685 | 506 |
| sample_D_business.txt | 723 | 681 | 517 | 378 |
| sample_E_recipe.txt | 727 | 843 | 688 | 551 |
| sample_F_sns.txt | 747 | 801 | 597 | 465 |

## 考察

- **Gemini が最もトークン効率が良い**。同一テキストに対して最も少ないトークン数で表現できている。
- **Claude が最もトークン数が多い**。Gemini と比較すると約1.6〜1.8倍のトークンを消費する。
- **OpenAI は中間**。Claude より少なく、Gemini より多い。
- **同一プロバイダ内ではモデル間の差はほぼゼロ**。これはモデルサイズに関わらず同じトークナイザを共有しているためと考えられる。
  - Claude のみ Opus が他モデルより +1 トークンだが、これはシステムプロンプトの内部処理の差と推測される。
- 日本語テキストにおけるトークン効率は **Gemini > OpenAI > Claude** の順。特にひらがなのみのテキスト（sample_1）で差が顕著に出ており、トークナイザの日本語文字の分割粒度の違いが影響していると考えられる。

## 全モデル詳細データ

<details>
<summary>クリックで展開</summary>

| ファイル | claude-haiku-4-5 | claude-opus-4-6 | claude-sonnet-4-5 | claude-sonnet-4-6 | gemini-2.5-flash-lite | gemini-2.5-flash | gemini-2.5-pro | gemini-3-flash-preview | gemini-3.1-flash-lite-preview | gemini-3.1-pro-preview | gpt-5-mini | gpt-5.1 | gpt-5.2 | gpt-5.4 |
|---------|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| sample_1_hiragana.txt | 960 | 961 | 960 | 961 | 591 | 591 | 591 | 591 | 591 | 591 | 800 | 800 | 800 | 800 |
| sample_2_kanji_technical.txt | 808 | 809 | 808 | 809 | 497 | 497 | 497 | 497 | 497 | 497 | 736 | 736 | 736 | 736 |
| sample_3_mixed.txt | 774 | 775 | 774 | 775 | 466 | 466 | 466 | 466 | 466 | 466 | 635 | 635 | 635 | 635 |
| sample_A_news.txt | 962 | 963 | 962 | 963 | 659 | 659 | 659 | 659 | 659 | 659 | 879 | 879 | 879 | 879 |
| sample_B_legal.txt | 858 | 859 | 858 | 859 | 570 | 570 | 570 | 570 | 570 | 570 | 750 | 750 | 750 | 750 |
| sample_C_literary.txt | 842 | 843 | 842 | 843 | 506 | 506 | 506 | 506 | 506 | 506 | 685 | 685 | 685 | 685 |
| sample_D_business.txt | 681 | 682 | 681 | 682 | 378 | 378 | 378 | 378 | 378 | 378 | 517 | 517 | 517 | 517 |
| sample_E_recipe.txt | 843 | 844 | 843 | 844 | 551 | 551 | 551 | 551 | 551 | 551 | 688 | 688 | 688 | 688 |
| sample_F_sns.txt | 801 | 802 | 801 | 802 | 465 | 465 | 465 | 465 | 465 | 465 | 597 | 597 | 597 | 597 |

</details>
