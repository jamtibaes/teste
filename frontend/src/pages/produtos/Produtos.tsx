import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus } from "lucide-react";
import { produtos as api, fornecedores } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import styles from "../shared/CrudPage.module.css";

const TIPO_OPTIONS = ["coletor", "leitor_codigo_barras", "impressora_termica", "access_point", "acessorio", "outro"];

export default function Produtos() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<any>(null);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["produtos"], queryFn: api.list });
  const { data: catList = [] } = useQuery({ queryKey: ["categorias"], queryFn: api.categorias });
  const { data: fornList = [] } = useQuery({ queryKey: ["fornecedores"], queryFn: fornecedores.list });

  const saveMut = useMutation({
    mutationFn: (d: any) => editing ? api.update(editing.id, d) : api.create(d),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["produtos"] }); close_(); },
  });

  const deleteMut = useMutation({
    mutationFn: api.delete,
    onSuccess: () => qc.invalidateQueries({ queryKey: ["produtos"] }),
  });

  function open(row?: any) { setEditing(row ?? null); setForm(row ?? { tipo_produto: "outro", controla_serial: true, controla_rfid: false }); setModalOpen(true); }
  function close_() { setModalOpen(false); setEditing(null); setForm({}); }
  const f = (key: string) => ({ value: form[key] ?? "", onChange: (e: any) => setForm({ ...form, [key]: e.target.value }) });

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Part Number", accessor: "part_number" as const },
    { header: "Descrição", accessor: "descricao" as const },
    { header: "Tipo", accessor: "tipo_produto" as const },
    {
      header: "Ações",
      accessor: (r: any) => (
        <div className={styles.rowActions}>
          <Button size="sm" variant="secondary" onClick={() => open(r)}>Editar</Button>
          <Button size="sm" variant="danger" onClick={() => deleteMut.mutate(r.id)}>Excluir</Button>
        </div>
      ),
    },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1>Produtos</h1>
        <Button size="sm" onClick={() => open()}><Plus size={14} /> Novo</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>
      <Modal open={modalOpen} onClose={close_} title={editing ? "Editar Produto" : "Novo Produto"} size="lg">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <div className={styles.grid2}>
            <Input label="Part Number *" {...f("part_number")} required />
            <Input label="Descrição *" {...f("descricao")} required />
            <div className={styles.field}>
              <label>Fabricante</label>
              <select value={form.fabricante_id ?? ""} onChange={(e) => setForm({ ...form, fabricante_id: e.target.value ? +e.target.value : null })}>
                <option value="">—</option>
                {fornList.map((f: any) => <option key={f.id} value={f.id}>{f.nome}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Categoria</label>
              <select value={form.categoria_id ?? ""} onChange={(e) => setForm({ ...form, categoria_id: e.target.value ? +e.target.value : null })}>
                <option value="">—</option>
                {catList.map((c: any) => <option key={c.id} value={c.id}>{c.nome}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Tipo *</label>
              <select value={form.tipo_produto ?? "outro"} onChange={(e) => setForm({ ...form, tipo_produto: e.target.value })} required>
                {TIPO_OPTIONS.map((o) => <option key={o} value={o}>{o.replace(/_/g, " ")}</option>)}
              </select>
            </div>
            <div style={{ display: "flex", gap: 16, alignItems: "center", paddingTop: 20 }}>
              <label style={{ display: "flex", gap: 6, alignItems: "center", fontSize: 13 }}>
                <input type="checkbox" checked={!!form.controla_serial} onChange={(e) => setForm({ ...form, controla_serial: e.target.checked })} />
                Controla Serial
              </label>
              <label style={{ display: "flex", gap: 6, alignItems: "center", fontSize: 13 }}>
                <input type="checkbox" checked={!!form.controla_rfid} onChange={(e) => setForm({ ...form, controla_rfid: e.target.checked })} />
                Controla RFID
              </label>
            </div>
          </div>
          <div className={styles.field}>
            <label>Observação</label>
            <textarea rows={2} {...f("observacao")} />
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
