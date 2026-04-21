import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { Plus, Wifi } from "lucide-react";
import { inventarios as api, localizacoes } from "../../services/api";
import Table from "../../components/ui/Table";
import Button from "../../components/ui/Button";
import Modal from "../../components/ui/Modal";
import Input from "../../components/ui/Input";
import Badge from "../../components/ui/Badge";
import styles from "../shared/CrudPage.module.css";
import invStyles from "./Inventarios.module.css";

export default function Inventarios() {
  const qc = useQueryClient();
  const [modalOpen, setModalOpen] = useState(false);
  const [rfidModal, setRfidModal] = useState<number | null>(null);
  const [rfidInput, setRfidInput] = useState("");
  const [form, setForm] = useState<any>({});

  const { data = [], isLoading } = useQuery({ queryKey: ["inventarios"], queryFn: api.list });
  const { data: locList = [] } = useQuery({ queryKey: ["localizacoes"], queryFn: localizacoes.list });

  const saveMut = useMutation({
    mutationFn: api.create,
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["inventarios"] }); setModalOpen(false); setForm({}); },
  });

  const rfidMut = useMutation({
    mutationFn: ({ id, rfid }: { id: number; rfid: string }) => api.leituraRfid(id, rfid),
    onSuccess: () => { qc.invalidateQueries({ queryKey: ["inventarios"] }); setRfidInput(""); },
  });

  const concluirMut = useMutation({
    mutationFn: api.concluir,
    onSuccess: () => qc.invalidateQueries({ queryKey: ["inventarios"] }),
  });

  const columns = [
    { header: "#", accessor: "id" as const, width: "60px" },
    { header: "Localização ID", accessor: "localizacao_id" as const },
    { header: "Início", accessor: "data_inicio" as const },
    { header: "Status", accessor: (r: any) => <Badge label={r.status} /> },
    { header: "Itens lidos", accessor: "total_itens" as const },
    {
      header: "Ações",
      accessor: (r: any) => (
        <div className={styles.rowActions}>
          <Button size="sm" variant="secondary" onClick={() => setRfidModal(r.id)}><Wifi size={12} /> RFID</Button>
          {r.status === "em_andamento" && (
            <Button size="sm" variant="primary" onClick={() => concluirMut.mutate(r.id)}>Concluir</Button>
          )}
        </div>
      ),
    },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1>Inventário</h1>
        <Button size="sm" onClick={() => setModalOpen(true)}><Plus size={14} /> Novo</Button>
      </div>
      <div className={styles.tableWrap}>
        <Table columns={columns as any} data={data} keyField="id" loading={isLoading} />
      </div>

      <Modal open={modalOpen} onClose={() => setModalOpen(false)} title="Novo Inventário" size="sm">
        <form onSubmit={(e) => { e.preventDefault(); saveMut.mutate(form); }} className={styles.form}>
          <div className={styles.field}>
            <label>Localização *</label>
            <select value={form.localizacao_id ?? ""} onChange={(e) => setForm({ ...form, localizacao_id: +e.target.value })} required>
              <option value="">Selecione...</option>
              {locList.map((l: any) => <option key={l.id} value={l.id}>{l.nome}</option>)}
            </select>
          </div>
          <Input label="Data de Início *" type="date" value={form.data_inicio ?? new Date().toISOString().slice(0, 10)} onChange={(e) => setForm({ ...form, data_inicio: e.target.value })} required />
          <div className={styles.actions}>
            <Button type="button" variant="secondary" onClick={() => setModalOpen(false)}>Cancelar</Button>
            <Button type="submit" loading={saveMut.isPending}>Iniciar</Button>
          </div>
        </form>
      </Modal>

      <Modal open={rfidModal !== null} onClose={() => setRfidModal(null)} title="Leitura RFID" size="sm">
        <div className={invStyles.rfidPanel}>
          <p>Digite ou escaneie o código RFID do equipamento:</p>
          <Input
            value={rfidInput}
            onChange={(e) => setRfidInput(e.target.value)}
            placeholder="Ex: E2001000..."
            autoFocus
            onKeyDown={(e) => {
              if (e.key === "Enter" && rfidInput && rfidModal !== null) {
                rfidMut.mutate({ id: rfidModal, rfid: rfidInput });
              }
            }}
          />
          <Button
            onClick={() => rfidModal !== null && rfidMut.mutate({ id: rfidModal, rfid: rfidInput })}
            loading={rfidMut.isPending}
            disabled={!rfidInput}
          >
            Registrar Leitura
          </Button>
        </div>
      </Modal>
    </div>
  );
}
