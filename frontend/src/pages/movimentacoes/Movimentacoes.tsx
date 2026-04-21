import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus } from "lucide-react";
import { movimentacoes as api, equipamentos, localizacoes } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import styles from "../shared/CrudPage.module.css";

const TIPO_OPTIONS = ["recebimento", "transferencia", "envio", "retorno", "inventario", "manutencao", "baixa"];

export default function Movimentacoes() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["movimentacoes"], queryFn: api.list });
  const { data: equipList = [] } = useQuery({ queryKey: ["equipamentos"], queryFn: () => equipamentos.list() });
  const { data: locList = [] } = useQuery({ queryKey: ["localizacoes"], queryFn: localizacoes.list });

  const saveMut = useMutation({
    mutationFn: api.create,
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["movimentacoes"] }); setModalOpen(false); setForm({}); },
  });

  const f = (key: string) => ({ value: form[key] ?? "", onChange: (e: any) => setForm({ ...form, [key]: e.target.value }) });

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Equip. ID", accessor: "equipamento_id" as const },
    { header: "Tipo", accessor: "tipo" as const },
    { header: "Data", accessor: "data" as const },
    { header: "Destino ID", accessor: (r: any) => r.localizacao_destino_id ?? "—" },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1>Movimentações</h1>
        <Button size="sm" onClick={() => setModalOpen(true)}><Plus size={14} /> Nova</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>
      <Modal open={modalOpen} onClose={() => setModalOpen(false)} title="Nova Movimentação" size="md">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <div className={styles.grid2}>
            <div className={styles.field}>
              <label>Equipamento *</label>
              <select value={form.equipamento_id ?? ""} onChange={(e) => setForm({ ...form, equipamento_id: +e.target.value })} required>
                <option value="">Selecione...</option>
                {equipList.map((e: any) => <option key={e.id} value={e.id}>#{e.id} — {e.serial_number ?? e.patrimonio ?? "sem ID"}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Tipo *</label>
              <select value={form.tipo ?? ""} onChange={(e) => setForm({ ...form, tipo: e.target.value })} required>
                <option value="">Selecione...</option>
                {TIPO_OPTIONS.map((o) => <option key={o} value={o}>{o}</option>)}
              </select>
            </div>
            <div className={styles.field}>
              <label>Destino</label>
              <select value={form.localizacao_destino_id ?? ""} onChange={(e) => setForm({ ...form, localizacao_destino_id: e.target.value ? +e.target.value : null })}>
                <option value="">—</option>
                {locList.map((l: any) => <option key={l.id} value={l.id}>{l.nome}</option>)}
              </select>
            </div>
            <Input label="Data *" type="date" {...f("data")} required />
          </div>
          <div className={styles.field}>
            <label>Observação</label>
            <textarea rows={2} {...f("observacao")} />
          </div>
          <div className={styles.actions}>
            <Button type="button" variant="secondary" onClick={() => setModalOpen(false)}>Cancelar</Button>
            <Button type="submit" loading={saveMut.isPending}>Salvar</Button>
          </div>
        </form>
      </Modal>
    </div>
  );
}
