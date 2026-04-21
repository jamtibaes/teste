import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus } from "lucide-react";
import { fornecedores as api } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import styles from "../shared/CrudPage.module.css";

const TIPO_OPTIONS = ["fabricante", "distribuidor"];

export default function Fornecedores() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<any>(null);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["fornecedores"], queryFn: api.list });

  const saveMut = useMutation({
    mutationFn: (d: any) => editing ? api.update(editing.id, d) : api.create(d),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["fornecedores"] }); close_(); },
  });

  const deleteMut = useMutation({
    mutationFn: api.delete,
    onSuccess: () => qc.invalidateQueries({ queryKey: ["fornecedores"] }),
  });

  function open(row?: any) { setEditing(row ?? null); setForm(row ?? { tipo: "fabricante" }); setModalOpen(true); }
  function close_() { setModalOpen(false); setEditing(null); setForm({}); }

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Nome", accessor: "nome" as const },
    { header: "Tipo", accessor: "tipo" as const },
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
        <h1>Fornecedores</h1>
        <Button size="sm" onClick={() => open()}><Plus size={14} /> Novo</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>
      <Modal open={modalOpen} onClose={close_} title={editing ? "Editar Fornecedor" : "Novo Fornecedor"} size="sm">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <Input label="Nome *" value={form.nome ?? ""} onChange={(e) => setForm({ ...form, nome: e.target.value })} required />
          <div className={styles.field}>
            <label>Tipo *</label>
            <select value={form.tipo ?? "fabricante"} onChange={(e) => setForm({ ...form, tipo: e.target.value })} required>
              {TIPO_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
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
