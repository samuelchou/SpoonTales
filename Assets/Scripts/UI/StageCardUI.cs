using System;
using UnityEngine;
using UnityEngine.UI;

// 挑戰準備頁上的一張關卡卡片：縮圖、編號、標題、說明。由 ChallengeSetupUI 依 StageCatalog 生成。
public class StageCardUI : MonoBehaviour
{
    [SerializeField] private Button button;
    [SerializeField] private Image thumbnailImage;
    [SerializeField] private Text numberText;
    [SerializeField] private Text titleText;
    [SerializeField] private Text descriptionText;
    [Tooltip("目前選擇中的關卡才顯示")]
    [SerializeField] private GameObject selectedMark;
    [Tooltip("尚未開放的關卡才顯示（COMING SOON）")]
    [SerializeField] private GameObject lockedOverlay;

    public LevelData Level { get; private set; }
    public Button Button => button;

    public void Setup(int stageNumber, LevelData level, Action<LevelData> onSelect)
    {
        Level = level;
        name = $"StageCard_{stageNumber}";

        numberText.text = $"STAGE {stageNumber}";
        titleText.text = level.levelName;
        descriptionText.text = level.description;

        // 沒有縮圖時留下底色，不顯示白色方塊
        thumbnailImage.sprite = level.thumbnail;
        thumbnailImage.enabled = level.thumbnail != null;

        lockedOverlay.SetActive(!level.isUnlocked);
        button.interactable = level.isUnlocked;
        button.onClick.AddListener(() => onSelect(level));
    }

    public void SetSelected(bool selected)
    {
        selectedMark.SetActive(selected);
    }
}
