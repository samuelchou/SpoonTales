using System.Collections.Generic;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

// 檢查關卡資料有沒有接好：新增關卡後跑一次，就能抓到漏填標題、縮圖、Scene 沒加進 Build Settings 之類的問題。
public class StageSetupTests
{
    private const string CatalogPath = "Assets/Data/StageCatalog.asset";
    private const string StageBasePath = "Assets/Prefabs/Stage/Stage Base.prefab";

    private static List<LevelData> Stages => AssetDatabase.LoadAssetAtPath<StageCatalog>(CatalogPath).stages;
    private static IEnumerable<LevelData> Playable => Stages.Where(s => s.isUnlocked);

    [Test]
    public void Catalog_HasNoEmptySlotsAndUniqueIds()
    {
        Assert.IsNotEmpty(Stages);
        Assert.IsFalse(Stages.Any(s => s == null), "清單裡有空的欄位");
        CollectionAssert.AllItemsAreUnique(Stages.Select(s => s.levelId), "levelId 重複會讓最高分混在一起");
    }

    [Test]
    public void PlayableStages_HaveTitleDescriptionThumbnailAndScene()
    {
        string[] scenes = EditorBuildSettings.scenes.Where(s => s.enabled)
            .Select(s => System.IO.Path.GetFileNameWithoutExtension(s.path)).ToArray();
        foreach (LevelData stage in Playable)
        {
            Assert.IsNotEmpty(stage.levelName, stage.name);
            Assert.IsNotEmpty(stage.description, stage.name);
            Assert.IsNotNull(stage.thumbnail, $"{stage.name} 沒有縮圖");
            CollectionAssert.Contains(scenes, stage.sceneName, $"{stage.name} 的 Scene 沒有加進 Build Settings");
        }
    }

    [Test]
    public void PlayableStageScenes_UseStageBaseVariantWithEnvironmentAndData()
    {
        GameObject stageBase = AssetDatabase.LoadAssetAtPath<GameObject>(StageBasePath);
        foreach (LevelData stage in Playable)
        {
            string scenePath = EditorBuildSettings.scenes.First(s => s.path.EndsWith($"/{stage.sceneName}.unity")).path;
            GameObject variant = AssetDatabase.GetDependencies(scenePath, false)
                .Select(AssetDatabase.LoadAssetAtPath<GameObject>)
                .FirstOrDefault(p => p != null && PrefabUtility.GetCorrespondingObjectFromSource(p) == stageBase);

            Assert.IsNotNull(variant, $"{stage.sceneName} 沒有使用 Stage Base 的 variant");
            Assert.Greater(variant.transform.Find("Environment").childCount, 0, $"{variant.name} 沒有場景環境");

            var manager = new SerializedObject(variant.GetComponentInChildren<StageManager>());
            Assert.IsNotNull(manager.FindProperty("stageData").objectReferenceValue, $"{variant.name} 沒有指定 StageData");
        }
    }
}
