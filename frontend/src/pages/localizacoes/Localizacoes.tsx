import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus } from "lucide-react";
import { localizacoes as api } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import styles from "../shared/CrudPage.module.css";

const TIPO_OPTIONS = ["estoque", "armario", "prateleira", "cliente", "manutencao"];

export default function Localizacoes() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<any>(null);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["localizacoes"], queryFn: api.list });

  const saveMut = useMutation({
    mutationFn: (d: any) => editing ? api.update(editing.id, d) : api.create(d),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["localizacoes"] }); close_(); },
  });

  const deleteMut = useMutation({ mutationFn: api.delete, onSuccess: () => qc.invalidateQueries({ queryKey: ["localizacoes"] }) });

  function open(row?: any) { setEditing(row ?? null); setForm(row ?? { tipo: "armario" }); setModalOpen(true); }
  function close_() { setModalOpen(false); setEditing(null); setForm({}); }
  const f = (key: string) => ({ value: form[key] ?? "", onChange: (e: any) => setForm({ ...form, [key]: e.target.value }) });

  const flat: any[] = [];
  function flatten(items: any[], depth = 0) {
    for (const item of items) {
      flat.push({ ...item, _depth: depth });
      if (item.filhos?.length) flatten(item.filhos, depth + 1);
    }
  }
  flatten(data);

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Nome", accessor: (r: any) => <span style={{ paddingLeft: r._depth * 16 }}>{r.nome}</span> },
    { header: "Tipo", accessor: "tipo" as const },
    {
      header: "Ações",
      accessor: (r: any) => (
        <div className={styles.rowActions}>
          <Button size="sm" variant="secondary" onClick={() => open(r)}>Editar</Button>
          <Button size="sm" variant="secondary" onClick={() => { setForm({ tipo: "prateleira", localizacao_pai_id: r.id }); setEditing(null); setModalOpen(true); }}>+ Sub</Button>
          <Button size="sm" variant="danger" onClick={() => deleteMut.mutate(r.id)}>Excluir</Button>
        </div>
      ),
    },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1>Localizações</h1>
        <Button size="sm" onClick={() => open()}><Plus size={14} /> Novo</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={flat} keyField="id" loading={isLoading} />
      </div>
      <Modal open={modalOpen} onClose={close_} title={editing ? "Editar Localização" : "Nova Localização"} size="sm">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <Input label="Nome *" {...f("nome")} required />
          <div className={styles.field}>
            <label>Tipo *</label>
            <select value={form.tipo ?? "armario"} onChange={(e) => setForm({ ...form, tipo: e.target.value })} required>
              {TIPO_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
            </select>
          </div>
          <div className={styles.field}>
            <label>Pai</label>
            <select value={form.localizacao_pai_id ?? ""} onChange={(e) => setForm({ ...form, localizacao_pai_id: e.target.value ? +e.target.value : null })}>
              <option value="">— Raiz —</option>
              {flat.map((l: any) => <option key={l.id} value={l.id}>{l.nome}</option>)}
            </select>
          </div>
          <div className={styles.actions}>
            <Button type="button" variant="secondary" onClick={close_}>Cancelar</Button>
            <Button type="submit" loading={saveMut.isPending}>Salvar</Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}
