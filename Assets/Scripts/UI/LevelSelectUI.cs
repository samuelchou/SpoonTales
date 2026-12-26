using System.Collections.Generic;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

// 選關畫面：依 StageCatalog 為每個關卡生成一張卡片。卡片超出畫面寬度時可以左右捲動，
// 用鍵盤切換卡片時會自動捲到選取的那張。
public class LevelSelectUI : MonoBehaviour
{
    [SerializeField] private MainMenuUI mainMenuUI;
    [SerializeField] private StageCatalog catalog;
    [SerializeField] private StageCardUI cardPrefab;
    [SerializeField] private ScrollRect scrollRect;
    [SerializeField] private MenuCursor menuCursor;

    private readonly List<StageCardUI> cards = new List<StageCardUI>();
    private GameObject lastFocused;

    private void Awake()
    {
        for (int i = 0; i < catalog.stages.Count; i++)
        {
            LevelData level = catalog.stages[i];
            if (level == null) continue;

            StageCardUI card = Instantiate(cardPrefab, scrollRect.content);
            card.Setup(i, level, SelectLevel);
            cards.Add(card);
        }

        // 卡片是執行時才生成的，要通知游標重新收集按鈕
        if (menuCursor != null) menuCursor.RefreshButtons();
    }

    private void OnEnable()
    {
        LevelData current = GameSessionManager.Instance != null ? GameSessionManager.Instance.SelectedLevel : null;
        lastFocused = null;
        foreach (StageCardUI card in cards)
        {
            bool selected = card.Level == current;
            card.SetSelected(selected);
            if (selected && card.Button.interactable && EventSystem.current != null)
            {
                EventSystem.current.SetSelectedGameObject(card.gameObject);
            }
        }
    }

    private void LateUpdate()
    {
        GameObject focused = EventSystem.current != null ? EventSystem.current.currentSelectedGameObject : null;
        if (focused == lastFocused) return;

        lastFocused = focused;
        if (focused != null && focused.transform.IsChildOf(scrollRect.content))
        {
            ScrollTo((RectTransform)focused.transform);
        }
    }

    // 只在卡片超出可視範圍時捲動剛好足夠的距離
    private void ScrollTo(RectTransform card)
    {
        Canvas.ForceUpdateCanvases();
        RectTransform viewport = scrollRect.viewport;
        Bounds bounds = RectTransformUtility.CalculateRelativeRectTransformBounds(viewport, card);
        Rect view = viewport.rect;

        float shift = 0f;
        if (bounds.min.x < view.xMin) shift = view.xMin - bounds.min.x;
        else if (bounds.max.x > view.xMax) shift = view.xMax - bounds.max.x;

        if (shift != 0f)
        {
            scrollRect.StopMovement();
            scrollRect.content.anchoredPosition += new Vector2(shift, 0f);
        }
    }

    public void SelectLevel(LevelData level)
    {
        if (level == null || !level.isUnlocked) return;

        if (GameSessionManager.Instance != null)
        {
            GameSessionManager.Instance.SetLevel(level);
        }

        if (mainMenuUI != null) mainMenuUI.ShowMainMenu();
    }

    public void Back()
    {
        if (mainMenuUI != null) mainMenuUI.ShowMainMenu();
    }
}
