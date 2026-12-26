using UnityEngine;

[CreateAssetMenu(fileName = "LevelData", menuName = "SpoonTales/Level Data")]
public class LevelData : ScriptableObject
{
    public string levelId = "Level01";
    public string levelName = "Monster Shoot";
    public string sceneName = "Level01_MonsterShoot";
    [TextArea] public string description = "依照球的顏色與正確時機消滅靠近的怪物。";
    [Tooltip("選關畫面卡片上的縮圖（建議 16:9）")]
    public Sprite thumbnail;
    [Tooltip("取消勾選 = 選關畫面顯示 COMING SOON，不能選")]
    public bool isUnlocked = true;
}
