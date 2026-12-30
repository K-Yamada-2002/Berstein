import HazelPartitionedCertificate19
import HazelOrdinaryIdReplay19

namespace Berstein.HazelOrdinaryIdBinding19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelPartitionedCertificate19
open Berstein.HazelOrdinaryIdReplay19

theorem ordinary_enumeration_exact (rows : Rows) :
    ordinaryEnumeration rows=ordinaryIds rows := rfl

theorem ordinary_census_binding {rows : Rows} {ids : List Nat}
    {batches : List (List Nat)}
    (hc : ordinaryEnumerationCheck rows ids=true)
    (hp : batches.flatten.mergeSort=ids) :
    ordinaryIdPartitionCheck rows batches=true := by
  have H : ids=ordinaryEnumeration rows := by
    simpa [ordinaryEnumerationCheck] using hc
  simp [ordinaryIdPartitionCheck,hp,H,ordinary_enumeration_exact]

#print axioms ordinary_census_binding
end Berstein.HazelOrdinaryIdBinding19
