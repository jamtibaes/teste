import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus } from "lucide-react";
import { acessorios as api, fornecedores, produtos } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import styles from "../shared/CrudPage.module.css";

export default function Acessorios() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<any>(null);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["acessorios"], queryFn: api.list });
  const { data: fornList = [] } = useQuery({ queryKey: ["fornecedores"], queryFn: fornecedores.list });
  const { data: catList = [] } = useQuery({ queryKey: ["categorias"], queryFn: produtos.categorias });

  const saveMut = useMutation({
    mutationFn: (d: any) => editing ? api.update(editing.id, d) : api.create(d),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["acessorios"] }); close_(); },
  });

  const deleteMut = useMutation({ mutationFn: api.delete, onSuccess: () => qc.invalidateQueries({ queryKey: ["acessorios"] }) });

  function open(row?: any) { setEditing(row ?? null); setForm(row ?? {}); setModalOpen(true); }
  function close_() { setModalOpen(false); setEditing(null); setForm({}); }
  const f = (key: string) => ({ value: form[key] ?? "", onChange: (e: any) => setForm({ ...form, [key]: e.target.value }) });

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Part Number", accessor: "part_number" as const },
    { header: "Descrição", accessor: "descricao" as const },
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
        <h1>Acessórios</h1>
        <Button size="sm" onClick={() => open()}><Plus size={14} /> Novo</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>
      <Modal open={modalOpen} onClose={close_} title={editing ? "Editar Acessório" : "Novo Acessório"} size="md">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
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
