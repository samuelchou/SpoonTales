using System.Collections.Generic;
using UnityEngine;

// 選關畫面要列出的關卡清單，順序就是顯示順序，也是編號（第一筆 = STAGE 0）。
// 新增關卡：做一份 LevelData（標題、說明、縮圖、Scene），加進這個清單就會出現在選單上，不用改 UI。
[CreateAssetMenu(fileName = "StageCatalog", menuName = "SpoonTales/Stage Catalog")]
public class StageCatalog : ScriptableObject
{
    public List<LevelData> stages = new List<LevelData>();
}
