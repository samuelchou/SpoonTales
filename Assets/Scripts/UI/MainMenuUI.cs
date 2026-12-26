using UnityEngine;

// 主選單：只有「開始挑戰」與「退出」。關卡、難度的選擇都在 ChallengeSetupUI 那一頁。
public class MainMenuUI : MonoBehaviour
{
    [SerializeField] private GameObject mainMenuPanel;
    [SerializeField] private GameObject challengeSetupPanel;

    private void OnEnable()
    {
        ShowMainMenu();
    }

    public void ShowMainMenu()
    {
        mainMenuPanel.SetActive(true);
        challengeSetupPanel.SetActive(false);
    }

    public void ShowChallengeSetup()
    {
        mainMenuPanel.SetActive(false);
        challengeSetupPanel.SetActive(true);
    }

    public void QuitGame()
    {
#if UNITY_EDITOR
        // Application.Quit() 在編輯器裡沒有作用，改成停止 Play Mode
        UnityEditor.EditorApplication.isPlaying = false;
#else
        Application.Quit();
#endif
    }
}
