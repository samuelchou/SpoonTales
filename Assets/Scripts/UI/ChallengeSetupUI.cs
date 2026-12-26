using System.Collections.Generic;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.UI;

// 挑戰準備頁：在同一頁選關卡、選難度，再按「開始！」進入關卡。
// 依 StageCatalog 為每個關卡生成一張卡片。卡片超出畫面寬度時可以左右捲動，
// 用鍵盤切換卡片時會自動捲到選取的那張。
public class ChallengeSetupUI : MonoBehaviour
{
    [SerializeField] private MainMenuUI mainMenuUI;
    [SerializeField] private StageCatalog catalog;
    [SerializeField] private StageCardUI cardPrefab;
    [SerializeField] private ScrollRect scrollRect;
    [SerializeField] private DifficultyOptionUI[] difficultyOptions;
    [SerializeField] private Button startButton;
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

        foreach (DifficultyOptionUI option in difficultyOptions)
        {
            option.Setup(SelectDifficulty);
        }

        // 卡片是執行時才生成的，要通知游標重新收集按鈕
        if (menuCursor != null) menuCursor.RefreshButtons();
    }

    private void OnEnable()
    {
        lastFocused = null;
        RefreshSelection();

        // 打開頁面時游標先停在目前選擇的關卡
        LevelData current = GameSessionManager.Instance.SelectedLevel;
        StageCardUI currentCard = cards.Find(card => card.Level == current && card.Button.interactable);
        if (currentCard != null && EventSystem.current != null)
        {
            EventSystem.current.SetSelectedGameObject(currentCard.gameObject);
        }
    }

    private void Update()
    {
        if (Keyboard.current != null && Keyboard.current.escapeKey.wasPressedThisFrame)
        {
            Back();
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

    private void RefreshSelection()
    {
        GameSessionManager session = GameSessionManager.Instance;
        foreach (StageCardUI card in cards)
        {
            card.SetSelected(card.Level == session.SelectedLevel);
        }
        foreach (DifficultyOptionUI option in difficultyOptions)
        {
            option.SetSelected(option.Difficulty == session.SelectedDifficulty);
        }
        startButton.interactable = CanStart(session.SelectedLevel) && session.SelectedDifficulty != null;
    }

    private static bool CanStart(LevelData level)
    {
        return level != null && level.isUnlocked && !string.IsNullOrEmpty(level.sceneName);
    }

    private void SelectLevel(LevelData level)
    {
        GameSessionManager.Instance.SetLevel(level);
        RefreshSelection();
    }

    private void SelectDifficulty(DifficultyData difficulty)
    {
        GameSessionManager.Instance.SetDifficulty(difficulty);
        RefreshSelection();
    }

    public void StartChallenge()
    {
        LevelData level = GameSessionManager.Instance.SelectedLevel;
        if (CanStart(level)) SceneLoader.Load(level.sceneName);
    }

    public void Back()
    {
        mainMenuUI.ShowMainMenu();
    }
}
