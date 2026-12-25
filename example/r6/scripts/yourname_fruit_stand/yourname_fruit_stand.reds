// Written by make_vendor.wscript. Run it again rather than editing this file.

module yourname_fruit_stand

// The map's tooltip takes its words from the icon. This replaces them for this vendor's marker only.
@wrapMethod(WorldMapTooltipController)
public func SetData(const data: script_ref<WorldMapTooltipData>, menu: ref<WorldMapMenuGameController>) -> Void {
  wrappedMethod(data, menu);
  let entry: wref<JournalEntry> = Deref(data).journalEntry;
  if !IsDefined(entry) || NotEquals(entry.GetId(), "yourname_fruit_stand") {
    return;
  }
  inkTextRef.SetText(this.m_titleText, GetLocalizedTextByKey(n"yourname-fruit-stand-marker-title"));
  inkTextRef.SetText(this.m_descText, GetLocalizedTextByKey(n"yourname-fruit-stand-marker-description"));
  inkWidgetRef.SetVisible(this.m_descText, true);
  inkWidgetRef.SetVisible(this.m_lineBreak, true);
}
