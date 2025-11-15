import { useQuery } from '@tanstack/react-query'
import { expenseApi } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Plus, DollarSign, TrendingUp, Fuel, Calendar } from 'lucide-react'
import { formatCurrency, formatDate } from '@/lib/utils'

export default function Expenses() {
  const { data: expenses, isLoading } = useQuery({
    queryKey: ['expenses'],
    queryFn: async () => {
      const response = await expenseApi.getAll()
      return response.data
    },
  })

  const { data: summary } = useQuery({
    queryKey: ['expenses', 'summary'],
    queryFn: async () => {
      const response = await expenseApi.getSummary(undefined, 30)
      return response.data
    },
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-muted-foreground">Loading expenses...</div>
      </div>
    )
  }

  const totalExpenses = expenses?.reduce((sum: number, exp: any) => sum + exp.amount, 0) || 0
  const fuelExpenses = expenses?.filter((exp: any) => exp.category === 'fuel')
    .reduce((sum: number, exp: any) => sum + exp.amount, 0) || 0

  const getCategoryIcon = (category: string) => {
    switch (category) {
      case 'fuel':
        return <Fuel className="h-4 w-4" />
      default:
        return <DollarSign className="h-4 w-4" />
    }
  }

  const getCategoryColor = (category: string) => {
    const colors: any = {
      fuel: 'bg-blue-100 text-blue-700',
      maintenance: 'bg-orange-100 text-orange-700',
      repair: 'bg-red-100 text-red-700',
      parts: 'bg-purple-100 text-purple-700',
      insurance: 'bg-green-100 text-green-700',
      registration: 'bg-yellow-100 text-yellow-700',
    }
    return colors[category] || 'bg-gray-100 text-gray-700'
  }

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Expenses</h1>
          <p className="text-muted-foreground">
            Track and analyze your fleet expenses
          </p>
        </div>
        <Button>
          <Plus className="mr-2 h-4 w-4" />
          Add Expense
        </Button>
      </div>

      {/* Stats */}
      <div className="grid gap-4 md:grid-cols-4">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Total Expenses</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{formatCurrency(totalExpenses)}</div>
            <p className="text-xs text-muted-foreground">All time</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Last 30 Days</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {formatCurrency(summary?.summary?.reduce((sum: number, s: any) => sum + s.total, 0) || 0)}
            </div>
            <p className="text-xs text-muted-foreground">Current period</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <Fuel className="h-4 w-4" />
              Fuel Expenses
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{formatCurrency(fuelExpenses)}</div>
            <p className="text-xs text-muted-foreground">All time</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Transactions</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{expenses?.length || 0}</div>
            <p className="text-xs text-muted-foreground">Total records</p>
          </CardContent>
        </Card>
      </div>

      {/* Expense Breakdown */}
      {summary?.summary && summary.summary.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <TrendingUp className="h-5 w-5" />
              Expense Breakdown (Last 30 Days)
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {summary.summary.map((item: any) => (
                <div
                  key={item.category}
                  className="flex items-center justify-between"
                >
                  <div className="flex items-center gap-3">
                    <div className={`p-2 rounded-lg ${getCategoryColor(item.category)}`}>
                      {getCategoryIcon(item.category)}
                    </div>
                    <div>
                      <p className="font-medium capitalize">
                        {item.category.replace('_', ' ')}
                      </p>
                      <p className="text-sm text-muted-foreground">
                        {item.count} transaction{item.count !== 1 ? 's' : ''}
                      </p>
                    </div>
                  </div>
                  <div className="text-right">
                    <p className="font-semibold">{formatCurrency(item.total)}</p>
                    <p className="text-xs text-muted-foreground">
                      {formatCurrency(item.total / item.count)} avg
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}

      {/* Recent Expenses */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Calendar className="h-5 w-5" />
            Recent Expenses
          </CardTitle>
        </CardHeader>
        <CardContent>
          {expenses && expenses.length > 0 ? (
            <div className="space-y-3">
              {expenses.slice(0, 20).map((expense: any) => (
                <div
                  key={expense.id}
                  className="flex items-start justify-between border-b pb-3 last:border-0"
                >
                  <div className="flex-1">
                    <div className="flex items-center gap-2">
                      <p className="font-medium">{expense.title}</p>
                      <span
                        className={`text-xs px-2 py-1 rounded-full ${getCategoryColor(
                          expense.category
                        )}`}
                      >
                        {expense.category.replace('_', ' ')}
                      </span>
                    </div>
                    <div className="mt-1 flex items-center gap-4 text-sm text-muted-foreground">
                      <span>Vehicle #{expense.vehicle_id}</span>
                      <span>{formatDate(expense.expense_date)}</span>
                      {expense.vendor && <span>{expense.vendor}</span>}
                    </div>
                    {expense.description && (
                      <p className="mt-1 text-sm text-muted-foreground">
                        {expense.description}
                      </p>
                    )}
                    {expense.category === 'fuel' && expense.fuel_quantity && (
                      <div className="mt-1 text-sm text-muted-foreground">
                        {expense.fuel_quantity} {expense.fuel_unit} @ {formatCurrency(expense.fuel_price_per_unit)}/{expense.fuel_unit}
                      </div>
                    )}
                  </div>
                  <div className="text-right">
                    <p className="font-semibold text-lg">{formatCurrency(expense.amount)}</p>
                    {expense.payment_method && (
                      <p className="text-xs text-muted-foreground capitalize">
                        {expense.payment_method.replace('_', ' ')}
                      </p>
                    )}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8">
              <DollarSign className="mx-auto h-12 w-12 text-muted-foreground mb-4" />
              <h3 className="text-lg font-semibold mb-2">No expenses recorded</h3>
              <p className="text-muted-foreground mb-4">
                Start tracking your fleet expenses
              </p>
              <Button>
                <Plus className="mr-2 h-4 w-4" />
                Add First Expense
              </Button>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  )
}
