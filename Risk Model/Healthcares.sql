use Healthcares
go
SELECT*from patients;
select*from diagnoses;
SELECT*from labs;
SELECT*from outcomes;
select p.PatientID, p.Name, d.DiagnosisID, o.OutcomeID, l.TestName, l.result,l.NormalRange
from patients p
join diagnoses d on p.DiagnosisID = d.DiagnosisID
join outcomes o on p.OutcomeID = o.OutcomeID
join labs l on p.PatientID = l.PatientID
ORDER BY p.PatientID, l.TestName;
select d.DiagnosisName, l.TestName, avg(l.result) as AvgResult
from patients p
join diagnoses d on p.DiagnosisID= d.DiagnosisID
join labs l on p.PatientID=l.PatientID
GROUP BY d.DiagnosisName, l.TestName;
select p.PatientID, p.Name, count(*) as AbernormalCount
from patients p
join labs l on p.PatientID = l.PatientID
WHERE (l.TestName='Blood Sugar' and l.result>120) OR
(l.TestName='Cholestrol' and l.result>200) OR
(l.TestName='Hemoglobin' and l.result<13)
GROUP BY p.PatientID, p.Name
ORDER BY AbernormalCount desc;
SELECT d.DiagnosisName, sum(p.treatmentcost) as TotalCost
from patients p
join diagnoses d on p.DiagnosisID=d.DiagnosisID
group BY d.DiagnosisName
order by TotalCost desc;
select p.PatientID, p.Name, p.Age, d.DiagnosisName, o.OutcomeName
from patients p
JOIN diagnoses d on p.DiagnosisID=d.DiagnosisID
join outcomes o on p.OutcomeID=o.OutcomeID
where p.age>60 and gender = 'M' and o.OutcomeName != 'Recovered';
select l.TestName, l.result, p.AdmissionDate
from labs l
join patients p on l.PatientID= p.PatientID
where p.PatientID = 10
ORDER BY p.AdmissionDate;
select d.DiagnosisName, o.OutcomeName, count(*) as OutcomeCount
from patients p
join diagnoses d on p.DiagnosisID=d.DiagnosisID
join outcomes o on p.OutcomeID=o.OutcomeID
GROUP BY d.DiagnosisName, o.OutcomeName
ORDER BY d.DiagnosisName, o.OutcomeName desc;
