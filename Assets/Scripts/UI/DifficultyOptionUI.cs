using System;
using UnityEngine;
using UnityEngine.UI;

// 挑戰準備頁上的一個難度按鈕。名稱寫在場景裡，下方的說明（命數、得分倍率）由 DifficultyData 產生，
// 之後調整難度數值時畫面會自動跟著變。
public class DifficultyOptionUI : MonoBehaviour
{
    [SerializeField] private DifficultyData difficulty;
    [SerializeField] private Button button;
    [SerializeField] private Text detailText;
    [Tooltip("目前選擇中的難度才顯示")]
    [SerializeField] private GameObject selectedMark;

    public DifficultyData Difficulty => difficulty;
    public Button Button => button;

    public void Setup(Action<DifficultyData> onSelect)
    {
        detailText.text = $"{difficulty.maxLives} 條命・得分 x{difficulty.scoreMultiplier:0.0}";
        button.onClick.AddListener(() => onSelect(difficulty));
    }

    public void SetSelected(bool selected)
    {
        selectedMark.SetActive(selected);
    }
}
