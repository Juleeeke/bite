// Zotero desktop: validate the prepared plan before touching any item.
const lib = Zotero.Libraries.userLibraryID;
const root = Zotero.Collections.getByLibraryAndKey(lib, task.root);
if (!root || root.name !== '01E-P型碲化铋综述') throw Error('Wrong collection');
const prepared = [];
for (const row of task.plan) {
    const item = await Zotero.Items.getByLibraryAndKeyAsync(lib, row.key);
    if (!item || item.deleted || !item.inCollection(root.id) ||
        item.getField('DOI').toLowerCase() !== row.doi) throw Error('Wrong item: ' + row.doi);
    for (const k of [row.dest, ...row.stale]) {
        const col = Zotero.Collections.getByLibraryAndKey(lib, k);
        if (!col || col.parentID !== root.id) throw Error('Wrong classification: ' + k);
    }
    if (!Zotero.File.pathToFile(row.path).exists()) throw Error('Missing local PDF: ' + row.doi);
    prepared.push([item, row]);
}
let linked = 0, changed = 0;
for (const [item, row] of prepared) {
    if (row.attach) {
        const attachments = await Zotero.Items.getAsync(item.getAttachments());
        if (!attachments.some(a => a.isLinkedFileAttachment() && a.getFilePath() === row.path)) {
            await Zotero.Attachments.linkFromFile({file:row.path, parentItemID:item.id,
                title:row.title, contentType:'application/pdf'});
            linked++;
        }
    }
    for (const key of row.stale) item.removeFromCollection(key);
    item.addToCollection(row.dest);
    item.removeTag('状态:待获取全文');
    item.addTag('状态:已有全文PDF');
    const extra = item.getField('extra');
    if (/^Curation_Status: metadata_only$/m.test(extra)) {
        item.setField('extra',extra.replace(/^Curation_Status: metadata_only$/m,'Curation_Status: ' + row.status));
    }
    if (item.hasChanged()) {
        await item.saveTx();
        changed++;
    }
}
return JSON.stringify({linked,changed});
